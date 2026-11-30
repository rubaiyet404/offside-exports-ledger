/**
 * OFFSIDE EXPORTS — Secure Steadfast Courier API Relay (Google Apps Script)
 * ------------------------------------------------------------------------
 * Deploy Steps (takes ~1 minute):
 * 1. Go to https://script.google.com and click "New Project".
 * 2. Paste this entire file into Code.gs (replacing existing empty function).
 * 3. Paste your Steadfast Merchant Api-Key and Secret-Key below
 *    (from https://portal.packzy.com -> API), or store them in
 *    Project Settings -> Script Properties as STEADFAST_API_KEY / STEADFAST_SECRET_KEY.
 * 4. Click Deploy -> New deployment -> Select type: Web app:
 *    - Description: Offside Exports Steadfast Relay
 *    - Execute as: Me
 *    - Who has access: Anyone
 * 5. Authorize once, copy the Web App URL (https://script.google.com/macros/s/.../exec),
 *    and paste it into Invoice Studio -> Steadfast Settings on your website.
 *
 * Security:
 * - Your Steadfast keys stay hidden inside your private Google Apps Script account.
 * - Every POST request requires a valid Firebase Auth ID Token belonging to an
 *   email-verified & Admin-approved Offside Exports member.
 */

const STEADFAST_API_KEY_FALLBACK = "PASTE_YOUR_STEADFAST_API_KEY";
const STEADFAST_SECRET_KEY_FALLBACK = "PASTE_YOUR_STEADFAST_SECRET_KEY";

const STEADFAST_BASE_URL = "https://portal.packzy.com/api/v1";
const FIREBASE_WEB_API_KEY = "AIzaSyB2JyPThnX0x1exOgXZU0NiZRypvuCLwYU";
const FIREBASE_RTDB_URL = "https://offside-exports-default-rtdb.firebaseio.com";
const SUPER_ADMIN_EMAIL = "robayet241-35-344@diu.edu.bd";

function getSteadfastCredentials_() {
  const props = PropertiesService.getScriptProperties();
  const apiKey = (props.getProperty("STEADFAST_API_KEY") || STEADFAST_API_KEY_FALLBACK || "").trim();
  const secretKey = (props.getProperty("STEADFAST_SECRET_KEY") || STEADFAST_SECRET_KEY_FALLBACK || "").trim();
  if (!apiKey || apiKey.indexOf("PASTE_") === 0 || !secretKey || secretKey.indexOf("PASTE_") === 0) {
    return null;
  }
  return { apiKey: apiKey, secretKey: secretKey };
}

function jsonOutput_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function verifyAuthorizedMember_(idToken) {
  if (!idToken || typeof idToken !== "string") {
    return { authorized: false, error: "Missing member authentication token." };
  }

  try {
    const lookupResp = UrlFetchApp.fetch(
      "https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=" + encodeURIComponent(FIREBASE_WEB_API_KEY),
      {
        method: "post",
        contentType: "application/json",
        payload: JSON.stringify({ idToken: idToken }),
        muteHttpExceptions: true
      }
    );
    if (lookupResp.getResponseCode() !== 200) {
      return { authorized: false, error: "Invalid or expired Firebase session token." };
    }
    const lookupJson = JSON.parse(lookupResp.getContentText() || "{}");
    const user = (lookupJson.users && lookupJson.users[0]) || null;
    if (!user || !user.localId) {
      return { authorized: false, error: "Authenticated member account not found." };
    }
    if (!user.emailVerified) {
      return { authorized: false, error: "Email verification required before booking parcels." };
    }

    const emailLower = String(user.email || "").trim().toLowerCase();
    if (emailLower === SUPER_ADMIN_EMAIL) {
      return { authorized: true, uid: user.localId, email: emailLower, isAdmin: true };
    }

    // Verify approved status against Firebase Realtime Database rules using caller's ID token
    const approvedResp = UrlFetchApp.fetch(
      FIREBASE_RTDB_URL + "/approved_members/" + encodeURIComponent(user.localId) + "/approved.json?auth=" + encodeURIComponent(idToken),
      {
        method: "get",
        muteHttpExceptions: true
      }
    );
    if (approvedResp.getResponseCode() !== 200) {
      return { authorized: false, error: "Unable to verify team membership approval." };
    }
    const isApproved = JSON.parse(approvedResp.getContentText() || "false");
    if (isApproved !== true) {
      return { authorized: false, error: "Access denied: Admin approval required." };
    }

    return { authorized: true, uid: user.localId, email: emailLower, isAdmin: false };
  } catch (err) {
    return { authorized: false, error: "Auth check failed: " + err.message };
  }
}

function callSteadfastApi_(method, path, creds, payloadObj) {
  const options = {
    method: method,
    headers: {
      "Api-Key": creds.apiKey,
      "Secret-Key": creds.secretKey,
      "Content-Type": "application/json",
      "Accept": "application/json"
    },
    muteHttpExceptions: true
  };
  if (payloadObj) {
    options.payload = JSON.stringify(payloadObj);
  }
  const resp = UrlFetchApp.fetch(STEADFAST_BASE_URL + path, options);
  const code = resp.getResponseCode();
  const raw = resp.getContentText() || "{}";
  let data = {};
  try {
    data = JSON.parse(raw);
  } catch (e) {
    data = { rawText: raw };
  }
  return { httpCode: code, data: data };
}

function doGet() {
  return jsonOutput_({
    ok: true,
    service: "Offside Exports Steadfast Courier Relay",
    version: "2.0"
  });
}

function doPost(e) {
  try {
    const rawBody = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    const body = JSON.parse(rawBody);

    // 1. Strict Firebase Member Security Verification
    const auth = verifyAuthorizedMember_(body.idToken);
    if (!auth.authorized) {
      return jsonOutput_({ ok: false, error: auth.error || "Unauthorized access." });
    }

    // 2. Verify Steadfast Merchant Credentials are configured
    const creds = getSteadfastCredentials_();
    if (!creds) {
      return jsonOutput_({
        ok: false,
        error: "Steadfast Api-Key / Secret-Key not configured in Google Apps Script yet."
      });
    }

    const action = String(body.action || "").trim();

    // Action 1: Test Connection & Check Merchant Balance
    if (action === "test_connection") {
      const res = callSteadfastApi_("get", "/get_balance", creds, null);
      if (res.httpCode >= 200 && res.httpCode < 300 && res.data && res.data.status === 200) {
        return jsonOutput_({
          ok: true,
          balance: res.data.current_balance !== undefined ? res.data.current_balance : 0
        });
      }
      return jsonOutput_({
        ok: false,
        error: (res.data && res.data.message) ? res.data.message : ("Steadfast returned HTTP " + res.httpCode)
      });
    }

    // Action 2: Create Parcel Order (direct create + smart invoice-collision retry)
    if (action === "create_order") {
      const rawInvoice = String(body.invoice || "").trim();
      const baseInvoice = rawInvoice
        .replace(/[^a-zA-Z0-9_-]/g, "-")
        .replace(/-+/g, "-")
        .replace(/^-+|-+$/g, "")
        .substring(0, 85) || ("OE-" + Date.now());
      const recipientName = String(body.recipient_name || "").replace(/[{};<>$]/g, " ").trim().substring(0, 100);
      const recipientPhone = String(body.recipient_phone || "").trim();
      const recipientAddress = String(body.recipient_address || "").replace(/[{};<>$]/g, " ").trim().substring(0, 490);
      const codAmount = Math.min(1000000, Math.max(0, Math.round(Number(body.cod_amount || 0))));
      const note = String(body.note || "").replace(/[{};<>$]/g, " ").trim().substring(0, 480);
      const itemDesc = String(body.item_description || note || "").replace(/[{};<>$]/g, " ").trim().substring(0, 255);
      const totalLot = Math.max(1, Math.round(Number(body.total_lot || 1)));

      if (!rawInvoice || !recipientName || !recipientPhone || !recipientAddress) {
        return jsonOutput_({
          ok: false,
          error: "Missing required parcel fields (invoice, name, phone, or address)."
        });
      }
      if (!/^01[3-9]\d{8}$/.test(recipientPhone)) {
        return jsonOutput_({
          ok: false,
          error: "Invalid 11-digit Bangladeshi phone number: " + recipientPhone
        });
      }

      const payload = {
        invoice: baseInvoice,
        recipient_name: recipientName,
        recipient_phone: recipientPhone,
        recipient_address: recipientAddress,
        cod_amount: codAmount,
        note: note,
        delivery_type: 0,
        total_lot: totalLot
      };
      if (itemDesc) payload.item_description = itemDesc;

      let finalInvoice = baseInvoice;
      let orderRes = callSteadfastApi_("post", "/create_order", creds, payload);

      const firstErrText = (
        (orderRes.data && (orderRes.data.message || (orderRes.data.errors && JSON.stringify(orderRes.data.errors)))) ||
        ""
      );
      const isInvoiceCollision = Boolean(
        (orderRes.data && orderRes.data.errors && orderRes.data.errors.invoice) ||
        /invoice.*(taken|already|exist|duplicate|repeat)/i.test(firstErrText)
      );

      // If an older/deleted invoice ID already exists in Steadfast, retry with a unique suffix
      // so the real customer order is never silently dropped.
      if (
        !(orderRes.httpCode >= 200 && orderRes.httpCode < 300 && orderRes.data && orderRes.data.status === 200 && orderRes.data.consignment && orderRes.data.consignment.consignment_id) &&
        isInvoiceCollision
      ) {
        finalInvoice = baseInvoice.substring(0, 75) + "-" + String(Date.now()).slice(-5);
        payload.invoice = finalInvoice;
        orderRes = callSteadfastApi_("post", "/create_order", creds, payload);
      }

      if (
        orderRes.httpCode >= 200 &&
        orderRes.httpCode < 300 &&
        orderRes.data &&
        orderRes.data.status === 200 &&
        orderRes.data.consignment &&
        orderRes.data.consignment.consignment_id
      ) {
        return jsonOutput_({
          ok: true,
          alreadyBooked: false,
          usedInvoice: finalInvoice,
          consignment: orderRes.data.consignment
        });
      }

      let errMsg = "";
      if (orderRes.data && orderRes.data.errors && typeof orderRes.data.errors === "object") {
        const parts = [];
        Object.keys(orderRes.data.errors).forEach(function(k) {
          const val = orderRes.data.errors[k];
          parts.push(k + ": " + (Array.isArray(val) ? val.join(", ") : String(val)));
        });
        errMsg = parts.join(" | ");
      }
      if (!errMsg) {
        errMsg =
          (orderRes.data && (orderRes.data.message || orderRes.data.rawText)) ||
          ("Steadfast create_order failed (HTTP " + orderRes.httpCode + ")");
      }
      return jsonOutput_({ ok: false, error: String(errMsg).substring(0, 300) });
    }

    // Action 3: Check Parcel Status by Consignment ID or Invoice
    if (action === "check_status") {
      const cid = String(body.consignment_id || "").trim();
      const invoice = String(body.invoice || "").trim();
      if (!cid && !invoice) {
        return jsonOutput_({ ok: false, error: "Provide consignment_id or invoice to track." });
      }
      const endpoint = cid
        ? "/status_by_cid/" + encodeURIComponent(cid)
        : "/status_by_invoice/" + encodeURIComponent(invoice);

      const stRes = callSteadfastApi_("get", endpoint, creds, null);
      if (stRes.httpCode >= 200 && stRes.httpCode < 300 && stRes.data && stRes.data.status === 200) {
        return jsonOutput_({
          ok: true,
          delivery_status: stRes.data.delivery_status || "unknown",
          consignment_id: stRes.data.consignment_id || cid || "",
          tracking_code: stRes.data.tracking_code || ""
        });
      }
      return jsonOutput_({
        ok: false,
        error: (stRes.data && stRes.data.message) || "Unable to fetch parcel status."
      });
    }

    return jsonOutput_({ ok: false, error: "Unknown action: " + action });
  } catch (err) {
    return jsonOutput_({ ok: false, error: "Relay error: " + err.message });
  }
}
