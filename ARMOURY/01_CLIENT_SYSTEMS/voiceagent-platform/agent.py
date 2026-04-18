#!/usr/bin/env python3
"""
Voice Agent Platform - Main Orchestrator
Handles inbound/outbound calls via 4-stage pipeline: Ingest → Enrich → Score → Report
Config-driven: med spa, real estate, outbound prospecting, etc. all use same code.
"""

import os
import asyncio
import yaml
from datetime import datetime
from fastapi import FastAPI, Request
from pydantic import BaseModel
from dotenv import load_dotenv

# Import stage handlers
from stages.ingest import call_receiver, transcription_handler
from stages.enrich import customer_lookup, context_builder, availability_checker
from stages.score import claude_conversation, qualification_score, decision_engine
from stages.report import calendar_sync, sms_dispatcher, crm_update, audit_logger, webhook_dispatcher

# Import integrations
from integrations.google_calendar import GoogleCalendarSync
from integrations.sms_handler import SMSHandler
from integrations.webhook_dispatcher import WebhookDispatcher
from common.error_recovery import ErrorRecovery
from common.audit_logging import AuditLogger

load_dotenv()

app = FastAPI()
audit_log = AuditLogger()
error_handler = ErrorRecovery()


class CallRequest(BaseModel):
    """Inbound Twilio webhook call metadata"""
    CallSid: str
    From: str
    To: str
    CallStatus: str
    AccountSid: str


class OutboundCampaign(BaseModel):
    """Outbound campaign config"""
    campaign_id: str
    leads: list[dict]  # [{name, phone, context}, ...]
    use_case: str  # med spa, real estate, outbound


def load_config(use_case: str) -> dict:
    """Load use case configuration from YAML"""
    config_path = f"configs/{use_case}_config.yaml"
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config not found: {config_path}")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    if not config:
        raise ValueError(f"Invalid config: {config_path}")

    return config


async def ingest_stage(call_sid: str, from_number: str, config: dict) -> dict:
    """Stage 0: Receive and transcribe inbound call"""
    try:
        call_data = await call_receiver.handle_inbound(call_sid, from_number, config)
        transcript = await transcription_handler.transcribe(call_data)

        return {
            "call_sid": call_sid,
            "from": from_number,
            "transcript": transcript,
            "timestamp": datetime.utcnow(),
            "status": "ingest_ok"
        }
    except Exception as e:
        await audit_log.log_error("INGEST", call_sid, str(e))
        return await error_handler.fallback_ingest(call_sid, from_number)


async def enrich_stage(ingest_result: dict, config: dict) -> dict:
    """Stage 1: Add context (calendar, CRM, customer lookup)"""
    try:
        customer = await customer_lookup.lookup(
            ingest_result["from"],
            config.get("crm", {})
        )

        context = await context_builder.build(
            ingest_result["transcript"],
            customer,
            config
        )

        availability = await availability_checker.check(
            context,
            config.get("integrations", {})
        )

        return {
            **ingest_result,
            "customer": customer,
            "context": context,
            "availability": availability,
            "status": "enrich_ok"
        }
    except Exception as e:
        await audit_log.log_error("ENRICH", ingest_result["call_sid"], str(e))
        return {**ingest_result, "status": "enrich_failed", "error": str(e)}


async def score_stage(enrich_result: dict, config: dict) -> dict:
    """Stage 2: Claude conversation + qualification scoring + decision"""
    try:
        # Multi-turn conversation with Claude
        conversation = await claude_conversation.run(
            enrich_result["transcript"],
            enrich_result["context"],
            config.get("prompts", {})
        )

        # Qualification score (rule-based + AI)
        score = await qualification_score.calculate(
            conversation,
            enrich_result["availability"],
            config.get("scoring_rules", {})
        )

        # Decision: book, escalate, or follow-up
        decision = await decision_engine.decide(
            score,
            enrich_result["availability"],
            config.get("escalation_rules", {})
        )

        return {
            **enrich_result,
            "conversation": conversation,
            "score": score,
            "decision": decision,
            "status": "score_ok"
        }
    except Exception as e:
        await audit_log.log_error("SCORE", enrich_result["call_sid"], str(e))
        return {**enrich_result, "status": "score_failed", "error": str(e)}


async def report_stage(score_result: dict, config: dict) -> dict:
    """Stage 3: Book appointment, send SMS, update CRM, log everything"""
    try:
        outcome = {"booking": None, "sms": None, "crm_update": None}

        # If decision = book, update calendar
        if score_result["decision"]["action"] == "book":
            outcome["booking"] = await calendar_sync.book(
                score_result["customer"],
                score_result["decision"]["time_slot"],
                config.get("integrations", {}).get("calendar", {})
            )

        # Send SMS confirmation or follow-up
        outcome["sms"] = await sms_dispatcher.send(
            score_result["from"],
            score_result["decision"],
            config
        )

        # Update CRM
        outcome["crm_update"] = await crm_update.update(
            score_result["customer"],
            score_result["decision"],
            config
        )

        # Fire webhooks (Google Sheets, Zapier, etc.)
        await webhook_dispatcher.dispatch(
            score_result,
            outcome,
            config
        )

        # Log everything
        await audit_log.log_call(
            call_sid=score_result["call_sid"],
            transcript=score_result["transcript"],
            decision=score_result["decision"],
            outcome=outcome,
            cost=estimate_cost(score_result)
        )

        return {
            **score_result,
            "outcome": outcome,
            "status": "report_ok"
        }
    except Exception as e:
        await audit_log.log_error("REPORT", score_result["call_sid"], str(e))
        return {**score_result, "status": "report_failed", "error": str(e)}


async def run_pipeline(call_sid: str, from_number: str, use_case: str) -> dict:
    """Execute full 4-stage pipeline"""
    config = load_config(use_case)

    # Stage 0: Ingest
    ingest = await ingest_stage(call_sid, from_number, config)
    if ingest["status"] != "ingest_ok":
        return ingest

    # Stage 1: Enrich
    enrich = await enrich_stage(ingest, config)
    if enrich["status"] != "enrich_ok":
        return enrich

    # Stage 2: Score
    score = await score_stage(enrich, config)
    if score["status"] != "score_ok":
        return score

    # Stage 3: Report
    report = await report_stage(score, config)

    return report


def estimate_cost(call_data: dict) -> dict:
    """Estimate Twilio + Claude API cost for this call"""
    # Rough estimates: Twilio $0.02–0.15/min, Claude $0.003–0.015 per 1k tokens
    transcript_length = len(call_data.get("transcript", "").split())
    call_duration_minutes = call_data.get("duration_minutes", 3)

    twilio_cost = 0.10 * call_duration_minutes  # ~£0.10/min average
    claude_cost = (transcript_length / 100) * 0.01  # ~£0.01 per 100 words

    return {
        "twilio": round(twilio_cost, 3),
        "claude": round(claude_cost, 3),
        "total": round(twilio_cost + claude_cost, 3)
    }


@app.post("/inbound")
async def handle_inbound_call(request: CallRequest):
    """Webhook for inbound Twilio calls"""
    use_case = request.To.split('@')[0].lower()  # Extract from phone routing

    result = await run_pipeline(
        call_sid=request.CallSid,
        from_number=request.From,
        use_case=use_case or "medspa"  # default to med spa
    )

    return {"status": result["status"], "decision": result.get("decision")}


@app.post("/outbound")
async def launch_outbound_campaign(campaign: OutboundCampaign):
    """Launch outbound prospecting campaign"""
    results = []
    config = load_config(campaign.use_case)

    for lead in campaign.leads:
        # Simulate outbound call initiation (in production: Twilio Agent API)
        call_sid = f"OUTBOUND_{campaign.campaign_id}_{len(results)}"

        result = await run_pipeline(
            call_sid=call_sid,
            from_number=config.get("from_number", ""),
            use_case=campaign.use_case
        )

        results.append(result)

    return {"campaign_id": campaign.campaign_id, "calls": len(results), "results": results}


@app.get("/health")
async def health_check():
    return {"status": "ok", "timestamp": datetime.utcnow()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
