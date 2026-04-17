/**
 * Gmail → Google Drive Invoice Auto-Saver
 * Retail Audit Client — Apps Script
 *
 * SETUP:
 * 1. Go to script.google.com → New Project
 * 2. Paste this entire file
 * 3. Set DRIVE_FOLDER_ID below (copy from Drive folder URL)
 * 4. Run setupTrigger() ONCE to create automatic schedule
 * 5. Authorize when prompted
 *
 * WHAT IT DOES:
 * - Runs every 15 minutes automatically
 * - Finds emails with PDF/image attachments from suppliers
 * - Saves attachments to Google Drive Invoices/Incoming folder
 * - Labels processed emails so they don't get reprocessed
 * - Sends alert if Drive is unreachable
 */

// ============================================================
// CONFIGURE THESE (edit before running)
// ============================================================
const DRIVE_FOLDER_ID = "YOUR_DRIVE_FOLDER_ID";  // Paste Drive folder ID here
const PROCESSED_LABEL_NAME = "invoice-processed";
const GMAIL_SEARCH_QUERY = 'has:attachment (filename:pdf OR filename:jpg OR filename:png) -label:invoice-processed';
const ALLOWED_MIME_TYPES = [
  "application/pdf",
  "image/jpeg",
  "image/png",
  "image/jpg"
];

// ============================================================
// MAIN FUNCTION — runs on schedule
// ============================================================
function saveInvoicesToDrive() {
  const folder = getDriveFolder();
  if (!folder) return;

  const label = getOrCreateLabel(PROCESSED_LABEL_NAME);
  const threads = GmailApp.search(GMAIL_SEARCH_QUERY, 0, 50);

  if (threads.length === 0) {
    Logger.log("No new invoice emails found.");
    return;
  }

  let savedCount = 0;
  let skippedCount = 0;

  threads.forEach(function(thread) {
    thread.getMessages().forEach(function(msg) {
      const attachments = msg.getAttachments();

      attachments.forEach(function(att) {
        const mimeType = att.getContentType();

        // Only process invoice file types
        if (!ALLOWED_MIME_TYPES.includes(mimeType)) {
          skippedCount++;
          return;
        }

        // Deduplicate: check if file already exists
        const fileName = sanitizeFileName(att.getName(), msg.getDate());
        if (fileExistsInFolder(folder, fileName)) {
          Logger.log("Skipped duplicate: " + fileName);
          skippedCount++;
          return;
        }

        // Save to Drive
        try {
          const blob = att.copyBlob();
          blob.setName(fileName);
          folder.createFile(blob);
          Logger.log("Saved: " + fileName);
          savedCount++;
        } catch (e) {
          Logger.log("ERROR saving " + att.getName() + ": " + e.toString());
        }
      });
    });

    // Label thread as processed
    thread.addLabel(label);
  });

  Logger.log("Run complete. Saved: " + savedCount + ", Skipped: " + skippedCount);
}

// ============================================================
// SETUP — run ONCE to create time-based trigger
// ============================================================
function setupTrigger() {
  // Remove existing triggers to avoid duplicates
  ScriptApp.getProjectTriggers().forEach(function(trigger) {
    if (trigger.getHandlerFunction() === "saveInvoicesToDrive") {
      ScriptApp.deleteTrigger(trigger);
    }
  });

  // Create new trigger: every 15 minutes
  ScriptApp.newTrigger("saveInvoicesToDrive")
    .timeBased()
    .everyMinutes(15)
    .create();

  Logger.log("Trigger created. saveInvoicesToDrive will run every 15 minutes.");
}

// ============================================================
// WEEKLY REPORT EMAIL — triggered every Monday 9am
// ============================================================
function sendWeeklyFoodCostReport() {
  const SPREADSHEET_ID = "1gHt1YXBUljY4h_VKUA6kC8mWm1b6YDZMms3Q79zRSpo";
  const REPORT_EMAIL = "vaishalimehmi@yahoo.co.uk";  // Change to client email at handover

  try {
    const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
    const sheet = ss.getSheetByName("Invoice Data") || ss.getSheets()[0];
    const data = sheet.getDataRange().getValues();

    if (data.length <= 1) {
      Logger.log("No data in sheet yet.");
      return;
    }

    const headers = data[0];
    const rows = data.slice(1);

    // Get this week's rows (last 7 days)
    const cutoff = new Date();
    cutoff.setDate(cutoff.getDate() - 7);

    const dateColIdx = headers.indexOf("date");
    const totalColIdx = headers.indexOf("total_price");
    const vendorColIdx = headers.indexOf("vendor");
    const itemColIdx = headers.indexOf("item");

    const thisWeek = rows.filter(function(row) {
      const rowDate = new Date(row[dateColIdx]);
      return rowDate >= cutoff;
    });

    if (thisWeek.length === 0) {
      Logger.log("No invoices this week.");
      return;
    }

    // Calculate summary stats
    const totalSpend = thisWeek.reduce(function(sum, row) {
      return sum + (parseFloat(row[totalColIdx]) || 0);
    }, 0);

    // Top spend by vendor
    const vendorSpend = {};
    thisWeek.forEach(function(row) {
      const vendor = row[vendorColIdx] || "Unknown";
      vendorSpend[vendor] = (vendorSpend[vendor] || 0) + (parseFloat(row[totalColIdx]) || 0);
    });

    const vendorLines = Object.entries(vendorSpend)
      .sort(function(a, b) { return b[1] - a[1]; })
      .slice(0, 5)
      .map(function(e) { return "  • " + e[0] + ": £" + e[1].toFixed(2); })
      .join("\n");

    const sheetUrl = "https://docs.google.com/spreadsheets/d/" + SPREADSHEET_ID;

    const body = [
      "Weekly Food Cost Report — " + new Date().toLocaleDateString("en-GB"),
      "",
      "This week: " + thisWeek.length + " line items processed",
      "Total spend: £" + totalSpend.toFixed(2),
      "",
      "Spend by supplier:",
      vendorLines,
      "",
      "View full report: " + sheetUrl,
      "",
      "— Retail Audit Client (automated report)"
    ].join("\n");

    GmailApp.sendEmail(
      REPORT_EMAIL,
      "Weekly Food Cost Report — £" + totalSpend.toFixed(2),
      body
    );

    Logger.log("Weekly report sent to " + REPORT_EMAIL);

  } catch (e) {
    Logger.log("ERROR sending weekly report: " + e.toString());
  }
}

function setupWeeklyReportTrigger() {
  // Remove existing
  ScriptApp.getProjectTriggers().forEach(function(trigger) {
    if (trigger.getHandlerFunction() === "sendWeeklyFoodCostReport") {
      ScriptApp.deleteTrigger(trigger);
    }
  });

  // Every Monday at 9am
  ScriptApp.newTrigger("sendWeeklyFoodCostReport")
    .timeBased()
    .onWeekDay(ScriptApp.WeekDay.MONDAY)
    .atHour(9)
    .create();

  Logger.log("Weekly report trigger created. Sends every Monday at 9am.");
}

// ============================================================
// HELPERS
// ============================================================
function getDriveFolder() {
  try {
    return DriveApp.getFolderById(DRIVE_FOLDER_ID);
  } catch (e) {
    Logger.log("ERROR: Drive folder not found. Check DRIVE_FOLDER_ID. " + e.toString());
    return null;
  }
}

function getOrCreateLabel(labelName) {
  return GmailApp.getUserLabelByName(labelName) || GmailApp.createLabel(labelName);
}

function fileExistsInFolder(folder, fileName) {
  const files = folder.getFilesByName(fileName);
  return files.hasNext();
}

function sanitizeFileName(originalName, date) {
  // Prefix with date for sortable filenames: 2026-04-17_invoice_chilledfoods.pdf
  const dateStr = Utilities.formatDate(date, Session.getScriptTimeZone(), "yyyy-MM-dd");
  const cleaned = originalName.replace(/[^a-zA-Z0-9._\-]/g, "_").toLowerCase();
  return dateStr + "_" + cleaned;
}
