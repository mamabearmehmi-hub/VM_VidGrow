# Setup Guide — Google Drive + Sheets Integration

Follow these steps to connect Retail Audit Client to your Google Drive and Sheets.

---

## Prerequisites

- Google account with Drive + Sheets access
- `retail-audit-client/` folder in your Google Drive
- Service account (automated key-based auth)

---

## Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create new project: "Sandwich Shop Invoice Audit"
3. Wait for project creation (2-3 min)

---

## Step 2: Enable APIs

1. In Cloud Console, search for "Google Drive API"
2. Click **Enable**
3. Search for "Google Sheets API"
4. Click **Enable**

---

## Step 3: Create Service Account

1. In Cloud Console, go to **Service Accounts** (search top bar)
2. Click **Create Service Account**
3. Fill in:
   - Service account name: `invoice-auditor`
   - Service account ID: auto-filled
   - Description: "Automated invoice processing"
4. Click **Create and Continue**
5. Grant role: **Editor** (for now; can restrict later)
6. Click **Continue** → **Done**

---

## Step 4: Create Service Account Key

1. In Service Accounts list, click the account you created
2. Go to **Keys** tab
3. Click **Add Key** → **Create new key**
4. Choose **JSON**
5. Click **Create**
   - JSON file downloads automatically
6. Save as: `service-account-key.json` in your `RETAIL_AUDIT_CLIENT/` folder

---

## Step 5: Share Google Drive Folder

1. Open your Google Drive
2. Create folder: `SandwichShop/Invoices` (if not exists)
3. Inside, create subfolders:
   - `Inbox` (where you'll upload invoices)
   - `Processed` (auto-moved by system)
   - `Errors` (if something goes wrong)
4. Right-click `SandwichShop` → **Share**
5. Copy service account email from `service-account-key.json`
   - Look for: `"client_email": "invoice-auditor@..."`
6. Paste email in Share dialog
7. Grant **Editor** access
8. Click **Share**

---

## Step 6: Create Google Sheet

1. Go to [Google Sheets](https://sheets.new)
2. Create new sheet: "Sandwich Shop — Invoice Audit"
3. In first row, add headers:
   ```
   date | invoice_number | vendor | item | item_id | quantity | unit | unit_price | total_price | extracted_at | quality_score | approval_status
   ```
4. Get Spreadsheet ID from URL:
   - URL: `https://docs.google.com/spreadsheets/d/[SPREADSHEET_ID]/edit`
5. Copy ID (the long alphanumeric string)

---

## Step 7: Configure Client

1. In `RETAIL_AUDIT_CLIENT/` folder, copy `.env.example` → `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env`:
   ```
   GOOGLE_DRIVE_CREDENTIALS=./service-account-key.json
   GOOGLE_SHEETS_SPREADSHEET_ID=<paste-your-spreadsheet-id>
   DEMO_MODE=false
   ```

3. Save file

---

## Step 8: Test Integration

1. Upload a test invoice to `Google Drive → SandwichShop/Invoices/Inbox`
2. Run client (without `--demo` flag):
   ```bash
   python main.py --files /path/to/your/invoice.pdf
   ```
3. Check:
   - Logs in `runs/` folder
   - Data in Google Sheet (auto-appended)
   - Invoice moved to `Processed` folder

---

## Step 9: Set Up Automation (Optional)

To auto-process invoices every hour:

1. Create cron job (Linux/Mac):
   ```bash
   crontab -e
   ```
   Add:
   ```
   0 * * * * cd /path/to/RETAIL_AUDIT_CLIENT && python main.py --google-drive
   ```

2. Or use Google Apps Script (serverless):
   - See `automation/google_apps_script.gs` (if provided)

---

## Troubleshooting

### "Permission denied" error
- Check service account email in Google Drive sharing
- Verify role is **Editor** (not Viewer)

### "Spreadsheet not found" error
- Verify GOOGLE_SHEETS_SPREADSHEET_ID is correct (no spaces, full ID)
- Check spreadsheet is shared with service account

### "File not appended" error
- Check sheet has headers in first row
- Verify column names match (date, invoice_number, vendor, etc.)

### "No invoices found"
- Ensure folder path is exactly: `SandwichShop/Invoices/Inbox`
- Upload real PDF (not text file) to folder
- Check file is >5KB

---

## Next: Monitor & Maintain

1. **Weekly check:** Review invoice data in Google Sheet
2. **Edit reference data:** Update `ref/master_items.json` if new products
3. **Adjust thresholds:** Edit `config/retail-rules.yaml` if needed
4. **Archive old runs:** Move runs/ files to backup every month

---

**Support:** vaishalimehmi@yahoo.co.uk
