#!/usr/bin/env python3
"""
OFFSIDE EXPORTS - Customer Ledger & Payment Management Web Application Generator
Produces the complete, production-ready, beautiful index.html with embedded branding.
"""

import os

# Read the base64 logo if available
logo_base64 = ""
if os.path.exists('logo_base64.txt'):
    with open('logo_base64.txt', 'r', encoding='utf-8') as f:
        logo_base64 = f.read().strip()

# Read the safe Google Apps Script relay template if available
steadfast_relay_gs = ""
if os.path.exists('steadfast_apps_script_relay.gs'):
    with open('steadfast_apps_script_relay.gs', 'r', encoding='utf-8') as f:
        steadfast_relay_gs = f.read().replace('</script>', '<\\/script>')

HTML_CONTENT = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OFFSIDE EXPORTS | Customer Ledger, Cash Register & Invoice Studio</title>
  <link rel="icon" type="image/jpeg" href="__LOGO_DATA__">

  <!-- Google Fonts: Outfit & Plus Jakarta Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

  <!-- Font Awesome 6 Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

  <!-- PDF & High-Res PNG Invoice Export Libraries -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>

  <style>
    /* ==========================================================================
       1. THEME & DESIGN TOKENS
       Brand: OFFSIDE EXPORTS (Midnight Navy, Royal Cyber Blue, Gold & Crisp White)
       ========================================================================== */
    :root {
      color-scheme: dark;
      --bg-dark: #040914;
      --bg-surface: #081224;
      --bg-card: #0d1a33;
      --bg-card-hover: #122447;
      --bg-header: rgba(8, 18, 36, 0.88);
      --bg-table-head: #09152b;
      --bg-input: #040914;
      --bg-modal-overlay: rgba(3, 7, 18, 0.8);
      --border-subtle: #192d52;
      --border-light: rgba(59, 130, 246, 0.25);
      --border-row: rgba(255, 255, 255, 0.04);
      --divider-hairline: rgba(255, 255, 255, 0.05);

      --blue-primary: #1d4ed8;
      --blue-accent: #2563eb;
      --blue-glow: #38bdf8;
      --blue-glow-shadow: rgba(56, 189, 248, 0.25);

      --gold-primary: #d4af37;
      --gold-glow: #f59e0b;
      --gold-bg: rgba(245, 158, 11, 0.12);

      --bkash-pink: #e2136e;
      --bkash-glow: rgba(226, 19, 110, 0.3);
      --rocket-purple: #8b1fa8;
      --rocket-glow: rgba(139, 31, 168, 0.3);
      --whatsapp-green: #25d366;

      --text-main: #f1f5f9;
      --text-strong: #ffffff;
      --text-table: #e2e8f0;
      --text-table-head: #cbd5e1;
      --text-muted: #94a3b8;
      --text-dim: #64748b;

      --accent-green: #34d399;
      --accent-red: #f87171;
      --accent-rose: #fb7185;
      --accent-amber: #fbbf24;
      --accent-blue: #60a5fa;
      --accent-cyan: #38bdf8;
      --accent-purple: #c084fc;
      --accent-violet: #a78bfa;
      --accent-bkash: #ff529c;
      --accent-rocket: #d16ce9;
      --accent-nagad: #fb923c;
      --accent-wa: #4ade80;
      --accent-orange: #fb923c;
      --accent-yellow: #facc15;

      --status-paid-bg: rgba(16, 185, 129, 0.16);
      --status-paid-border: #10b981;
      --status-paid-text: #34d399;

      --status-partial-bg: rgba(245, 158, 11, 0.16);
      --status-partial-border: #f59e0b;
      --status-partial-text: #fbbf24;

      --status-due-bg: rgba(239, 68, 68, 0.16);
      --status-due-border: #ef4444;
      --status-due-text: #f87171;

      --radius-sm: 8px;
      --radius-md: 12px;
      --radius-lg: 16px;
      --radius-xl: 20px;
      --radius-pill: 9999px;

      --shadow-card: 0 10px 25px -5px rgba(0, 0, 0, 0.5), 0 8px 10px -6px rgba(0, 0, 0, 0.5);
      --shadow-header: 0 4px 20px rgba(0, 0, 0, 0.4);
      --shadow-modal: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
      --shadow-glow: 0 0 20px rgba(37, 99, 235, 0.25);

      --chip-bg: rgba(255, 255, 255, 0.12);
      --chip-color: #ffffff;
      --count-tag-bg: rgba(0, 0, 0, 0.35);
      --badge-muted-bg: rgba(255, 255, 255, 0.08);
      --progress-track-bg: rgba(255, 255, 255, 0.1);
      --hover-tint: rgba(255, 255, 255, 0.1);
    }

    :root[data-theme="light"] {
      color-scheme: light;
      --bg-dark: #f1f5f9;
      --bg-surface: #ffffff;
      --bg-card: #ffffff;
      --bg-card-hover: #f8fafc;
      --bg-header: rgba(255, 255, 255, 0.94);
      --bg-table-head: #f8fafc;
      --bg-input: #f8fafc;
      --bg-modal-overlay: rgba(15, 23, 42, 0.45);
      --border-subtle: #cbd5e1;
      --border-light: rgba(37, 99, 235, 0.35);
      --border-row: #e2e8f0;
      --divider-hairline: #e2e8f0;

      --blue-glow: #0284c7;
      --gold-primary: #b45309;
      --gold-bg: rgba(245, 158, 11, 0.14);

      --text-main: #0f172a;
      --text-strong: #0f172a;
      --text-table: #1e293b;
      --text-table-head: #475569;
      --text-muted: #475569;
      --text-dim: #64748b;

      --accent-green: #059669;
      --accent-red: #dc2626;
      --accent-rose: #e11d48;
      --accent-amber: #d97706;
      --accent-blue: #2563eb;
      --accent-cyan: #0284c7;
      --accent-purple: #7c3aed;
      --accent-violet: #6d28d9;
      --accent-bkash: #db2777;
      --accent-rocket: #7e22ce;
      --accent-nagad: #ea580c;
      --accent-wa: #15803d;
      --accent-orange: #ea580c;
      --accent-yellow: #ca8a04;

      --status-paid-bg: rgba(16, 185, 129, 0.12);
      --status-paid-text: #047857;
      --status-partial-bg: rgba(245, 158, 11, 0.14);
      --status-partial-text: #b45309;
      --status-due-bg: rgba(239, 68, 68, 0.12);
      --status-due-text: #b91c1c;

      --shadow-card: 0 4px 16px -2px rgba(15, 23, 42, 0.07), 0 2px 6px -1px rgba(15, 23, 42, 0.04);
      --shadow-header: 0 2px 14px rgba(15, 23, 42, 0.07);
      --shadow-modal: 0 24px 48px -12px rgba(15, 23, 42, 0.25);

      --chip-bg: rgba(15, 23, 42, 0.08);
      --chip-color: #0f172a;
      --count-tag-bg: rgba(15, 23, 42, 0.08);
      --badge-muted-bg: #e2e8f0;
      --progress-track-bg: #e2e8f0;
      --hover-tint: rgba(15, 23, 42, 0.06);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg-dark);
      background-image: 
        radial-gradient(circle at 15% 10%, rgba(37, 99, 235, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, rgba(226, 19, 110, 0.08) 0%, transparent 45%),
        radial-gradient(circle at 50% 50%, rgba(13, 26, 51, 0.6) 0%, transparent 80%);
      background-attachment: fixed;
      color: var(--text-main);
      min-height: 100vh;
      line-height: 1.5;
      overflow-x: hidden;
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }
    ::-webkit-scrollbar-track {
      background: var(--bg-surface);
    }
    ::-webkit-scrollbar-thumb {
      background: var(--border-subtle);
      border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: var(--blue-accent);
    }

    /* Container */
    .container {
      max-width: 1440px;
      margin: 0 auto;
      padding: 0 20px;
    }

    /* ==========================================================================
       2. TOP PROMINENT PAYMENT & BRAND HEADER
       ========================================================================== */
    .header-bar {
      background: var(--bg-header);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border-subtle);
      position: sticky;
      top: 0;
      z-index: 100;
      box-shadow: var(--shadow-header);
    }

    .header-inner {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 0;
      gap: 16px;
      flex-wrap: wrap;
    }

    .brand-section {
      display: flex;
      align-items: center;
      gap: 14px;
      text-decoration: none;
    }

    .brand-logo-wrap {
      position: relative;
      width: 52px;
      height: 52px;
      border-radius: 14px;
      overflow: hidden;
      border: 2px solid rgba(56, 189, 248, 0.6);
      box-shadow: 0 0 15px rgba(37, 99, 235, 0.4);
      background: #000;
      flex-shrink: 0;
    }

    .brand-logo-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }

    .brand-titles h1 {
      font-family: 'Outfit', sans-serif;
      font-size: 1.35rem;
      font-weight: 800;
      letter-spacing: 0.5px;
      background: linear-gradient(135deg, #ffffff 30%, #38bdf8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      line-height: 1.15;
    }

    .brand-subtitle {
      font-size: 0.78rem;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      gap: 6px;
      margin-top: 2px;
    }

    .estd-badge {
      background: var(--gold-bg);
      color: var(--gold-primary);
      padding: 1px 7px;
      border-radius: 6px;
      font-size: 0.7rem;
      font-weight: 700;
      border: 1px solid rgba(212, 175, 55, 0.3);
    }

    /* Payment Channels in Top Banner (Requested by User) */
    .payment-pills-bar {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .pay-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 7px 14px;
      border-radius: var(--radius-pill);
      font-size: 0.85rem;
      font-weight: 600;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      transition: all 0.2s ease;
      cursor: pointer;
      user-select: none;
    }

    .pay-pill:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }

    .pay-pill.bkash {
      border-color: rgba(226, 19, 110, 0.4);
      background: rgba(226, 19, 110, 0.1);
      color: var(--accent-bkash);
    }
    .pay-pill.bkash:hover {
      box-shadow: 0 0 16px var(--bkash-glow);
      border-color: #e2136e;
    }

    .pay-pill.rocket {
      border-color: rgba(139, 31, 168, 0.4);
      background: rgba(139, 31, 168, 0.1);
      color: var(--accent-rocket);
    }
    .pay-pill.rocket:hover {
      box-shadow: 0 0 16px var(--rocket-glow);
      border-color: #8b1fa8;
    }

    .pay-pill.whatsapp {
      border-color: rgba(37, 211, 102, 0.4);
      background: rgba(37, 211, 102, 0.1);
      color: var(--accent-wa);
      text-decoration: none;
    }
    .pay-pill.whatsapp:hover {
      box-shadow: 0 0 16px rgba(37, 211, 102, 0.3);
      border-color: var(--whatsapp-green);
    }

    .copy-chip {
      font-size: 0.72rem;
      background: var(--chip-bg);
      padding: 2px 7px;
      border-radius: 6px;
      margin-left: 2px;
      color: var(--chip-color);
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .theme-toggle-btn {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--accent-amber);
      font-size: 1.05rem;
      cursor: pointer;
      transition: all 0.22s ease;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
      flex-shrink: 0;
    }
    .theme-toggle-btn:hover {
      background: var(--bg-card-hover);
      border-color: var(--blue-accent);
      transform: translateY(-1px) rotate(12deg);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }

    .db-status-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 14px;
      border-radius: var(--radius-pill);
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: var(--accent-green);
      font-size: 0.78rem;
      font-weight: 600;
    }

    .status-dot-pulse {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 8px #10b981;
      animation: pulse 1.8s infinite;
    }

    @keyframes pulse {
      0% { opacity: 0.4; transform: scale(0.9); }
      50% { opacity: 1; transform: scale(1.15); }
      100% { opacity: 0.4; transform: scale(0.9); }
    }

    /* Buttons */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 9px 18px;
      border-radius: var(--radius-md);
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
      border: none;
      transition: all 0.2s ease;
      font-family: inherit;
      text-decoration: none;
    }

    .btn-primary {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4);
    }
    .btn-primary:hover {
      background: linear-gradient(135deg, #3b82f6, #2563eb);
      box-shadow: 0 6px 20px rgba(37, 99, 235, 0.6);
      transform: translateY(-1px);
    }

    .btn-success {
      background: linear-gradient(135deg, #10b981, #059669);
      color: #ffffff;
      box-shadow: 0 4px 14px rgba(16, 185, 129, 0.4);
    }
    .btn-success:hover {
      background: linear-gradient(135deg, #34d399, #10b981);
      box-shadow: 0 6px 20px rgba(16, 185, 129, 0.6);
      transform: translateY(-1px);
    }

    .btn-outline {
      background: transparent;
      border: 1px solid var(--border-subtle);
      color: var(--text-main);
    }
    .btn-outline:hover {
      background: var(--bg-card-hover);
      border-color: var(--blue-accent);
      color: var(--text-strong);
    }

    .btn-sm {
      padding: 6px 12px;
      font-size: 0.78rem;
      border-radius: var(--radius-sm);
    }

    /* ==========================================================================
       3. TOP SUMMARY KPI CARDS (Matching User's Google Sheet Headers)
       ========================================================================== */
    .summary-section {
      padding: 24px 0 16px 0;
    }

    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 16px;
    }

    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 20px 22px;
      position: relative;
      overflow: hidden;
      box-shadow: var(--shadow-card);
      transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .kpi-card:hover {
      transform: translateY(-3px);
      border-color: var(--border-light);
    }

    .kpi-card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 4px;
    }

    .kpi-card.bill::before { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
    .kpi-card.received::before { background: linear-gradient(90deg, #10b981, #34d399); }
    .kpi-card.due::before { background: linear-gradient(90deg, #ef4444, #f87171); }
    .kpi-card.clients::before { background: linear-gradient(90deg, #d4af37, #f59e0b); }

    .kpi-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 10px;
    }

    .kpi-title {
      font-size: 0.84rem;
      font-weight: 600;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .kpi-icon-wrap {
      width: 42px;
      height: 42px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.15rem;
    }

    .kpi-card.bill .kpi-icon-wrap { background: rgba(59, 130, 246, 0.15); color: var(--accent-blue); }
    .kpi-card.received .kpi-icon-wrap { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); }
    .kpi-card.due .kpi-icon-wrap { background: rgba(239, 68, 68, 0.15); color: var(--accent-red); }
    .kpi-card.clients .kpi-icon-wrap { background: rgba(212, 175, 55, 0.15); color: var(--gold-primary); }

    .kpi-value {
      font-family: 'Outfit', sans-serif;
      font-size: 1.9rem;
      font-weight: 800;
      color: var(--text-strong);
      line-height: 1.1;
      margin-bottom: 6px;
    }

    .kpi-meta {
      font-size: 0.78rem;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .progress-bar-bg {
      width: 100%;
      height: 6px;
      background: var(--progress-track-bg);
      border-radius: 3px;
      margin-top: 10px;
      overflow: hidden;
    }

    .progress-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, #10b981, #34d399);
      border-radius: 3px;
      transition: width 0.4s ease;
    }

    /* ==========================================================================
       4. CONTROLS, SEARCH & FILTER TOOLBAR
       ========================================================================== */
    .toolbar-section {
      padding: 10px 0 20px 0;
    }

    .toolbar-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 16px 20px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .toolbar-top-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .search-input-wrap {
      position: relative;
      flex: 1;
      min-width: 280px;
    }

    .search-input-wrap i {
      position: absolute;
      left: 14px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-dim);
      font-size: 0.9rem;
    }

    .search-input {
      width: 100%;
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      padding: 10px 14px 10px 38px;
      border-radius: var(--radius-md);
      color: var(--text-main);
      font-size: 0.88rem;
      font-family: inherit;
      outline: none;
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    .search-input:focus {
      border-color: var(--blue-accent);
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.3);
    }

    .search-input::placeholder {
      color: var(--text-dim);
    }

    .toolbar-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .filter-tabs-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      padding-top: 12px;
      border-top: 1px solid var(--divider-hairline);
    }

    .status-filter-pills {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .filter-pill {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
      padding: 6px 14px;
      border-radius: var(--radius-pill);
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s ease;
      font-family: inherit;
    }

    .filter-pill:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
    }

    .filter-pill.active {
      background: var(--blue-accent);
      border-color: var(--blue-accent);
      color: #ffffff;
      box-shadow: 0 2px 10px rgba(37, 99, 235, 0.4);
    }

    .filter-pill.active.due-pill {
      background: #ef4444;
      border-color: #ef4444;
      box-shadow: 0 2px 10px rgba(239, 68, 68, 0.4);
    }

    .filter-pill.active.partial-pill {
      background: #f59e0b;
      border-color: #f59e0b;
      box-shadow: 0 2px 10px rgba(245, 158, 11, 0.4);
    }

    .filter-pill.active.paid-pill {
      background: #10b981;
      border-color: #10b981;
      box-shadow: 0 2px 10px rgba(16, 185, 129, 0.4);
    }

    .count-tag {
      background: var(--count-tag-bg);
      padding: 1px 6px;
      border-radius: 8px;
      font-size: 0.72rem;
    }

    .filter-dropdowns {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .select-input {
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      color: var(--text-main);
      padding: 6px 12px;
      border-radius: var(--radius-sm);
      font-size: 0.8rem;
      font-family: inherit;
      outline: none;
      cursor: pointer;
    }
    .select-input:focus {
      border-color: var(--blue-accent);
    }

    /* ==========================================================================
       5. LEDGER TABLE SECTION (EXCEL LOOK & FEEL)
       ========================================================================== */
    .table-section {
      padding-bottom: 60px;
    }

    .table-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-card);
    }

    .table-header-meta {
      padding: 14px 20px;
      background: var(--bg-card);
      border-bottom: 1px solid var(--border-subtle);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }

    .table-title {
      font-size: 0.95rem;
      font-weight: 700;
      color: var(--text-strong);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .table-sub-hint {
      font-size: 0.76rem;
      color: var(--text-muted);
    }

    .table-responsive {
      width: 100%;
      overflow-x: auto;
    }

    .ledger-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.86rem;
      text-align: left;
    }

    .ledger-table thead th {
      background: var(--bg-table-head);
      color: var(--text-table-head);
      font-weight: 700;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.4px;
      padding: 14px 14px;
      border-bottom: 1px solid var(--border-subtle);
      white-space: nowrap;
    }

    .ledger-table thead th.text-right {
      text-align: right;
    }
    .ledger-table thead th.text-center {
      text-align: center;
    }

    .ledger-table tbody tr {
      border-bottom: 1px solid var(--border-row);
      transition: background 0.15s ease;
    }

    .ledger-table tbody tr:hover {
      background: rgba(37, 99, 235, 0.07);
    }

    .ledger-table tbody td {
      padding: 12px 14px;
      vertical-align: middle;
      color: var(--text-table);
    }

    .ledger-table tbody td.text-right {
      text-align: right;
    }
    .ledger-table tbody td.text-center {
      text-align: center;
    }

    .client-cell {
      font-weight: 600;
      color: var(--text-strong);
      display: flex;
      flex-direction: column;
    }

    .client-sub {
      font-size: 0.72rem;
      color: var(--text-muted);
      font-weight: normal;
    }

    .badge-status {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 10px;
      border-radius: var(--radius-pill);
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }

    .badge-status.paid {
      background: var(--status-paid-bg);
      color: var(--status-paid-text);
      border: 1px solid var(--status-paid-border);
    }

    .badge-status.partial {
      background: var(--status-partial-bg);
      color: var(--status-partial-text);
      border: 1px solid var(--status-partial-border);
    }

    .badge-status.due {
      background: var(--status-due-bg);
      color: var(--status-due-text);
      border: 1px solid var(--status-due-border);
    }

    .pay-badge {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 0.72rem;
      font-weight: 600;
    }
    .pay-badge.bkash {
      background: rgba(226, 19, 110, 0.15);
      color: var(--accent-bkash);
      border: 1px solid rgba(226, 19, 110, 0.3);
    }
    .pay-badge.rocket {
      background: rgba(139, 31, 168, 0.15);
      color: var(--accent-rocket);
      border: 1px solid rgba(139, 31, 168, 0.3);
    }
    .pay-badge.cash {
      background: rgba(16, 185, 129, 0.15);
      color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .pay-badge.nagad {
      background: rgba(249, 115, 22, 0.15);
      color: var(--accent-orange);
      border: 1px solid rgba(249, 115, 22, 0.3);
    }

    .amount-due-highlight {
      font-weight: 700;
      font-family: 'Outfit', sans-serif;
      font-size: 0.92rem;
      color: var(--accent-red);
    }
    .amount-due-highlight.cleared {
      color: var(--accent-green);
      font-weight: 500;
    }

    .amount-val {
      font-family: 'Outfit', sans-serif;
      font-weight: 600;
    }

    /* Actions in table */
    .row-actions {
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 6px;
    }

    .action-btn {
      width: 32px;
      height: 32px;
      border-radius: var(--radius-sm);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
      cursor: pointer;
      transition: all 0.18s ease;
      font-size: 0.82rem;
    }

    .action-btn:hover {
      background: var(--bg-card-hover);
      color: var(--text-strong);
      border-color: var(--blue-accent);
      transform: translateY(-1px);
    }

    .action-btn.pay:hover {
      background: #10b981;
      border-color: #10b981;
      color: #fff;
    }

    .action-btn.wa:hover {
      background: #25d366;
      border-color: #25d366;
      color: #fff;
    }

    .action-btn.del:hover {
      background: #ef4444;
      border-color: #ef4444;
      color: #fff;
    }

    .empty-state {
      padding: 60px 20px;
      text-align: center;
      color: var(--text-muted);
    }

    .empty-state i {
      font-size: 3rem;
      color: var(--text-dim);
      margin-bottom: 12px;
    }

    /* ==========================================================================
       6. MODAL DIALOGS
       ========================================================================== */
    .modal-overlay {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: var(--bg-modal-overlay);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      padding: 16px;
    }

    .modal-overlay.active {
      display: flex;
      animation: fadeIn 0.2s ease;
    }

    @keyframes fadeIn {
      from { opacity: 0; }
      to { opacity: 1; }
    }

    .modal-box {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-xl);
      width: 100%;
      max-width: 600px;
      max-height: 90vh;
      overflow-y: auto;
      box-shadow: var(--shadow-modal);
      animation: modalSlideUp 0.25s cubic-bezier(0.16, 1, 0.3, 1);
    }

    @keyframes modalSlideUp {
      from { transform: translateY(20px) scale(0.97); }
      to { transform: translateY(0) scale(1); }
    }

    .modal-header {
      padding: 18px 24px;
      border-bottom: 1px solid var(--border-subtle);
      display: flex;
      align-items: center;
      justify-content: space-between;
      position: sticky;
      top: 0;
      background: var(--bg-surface);
      z-index: 10;
    }

    .modal-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--text-strong);
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .modal-close-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      font-size: 1.2rem;
      cursor: pointer;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .modal-close-btn:hover {
      background: var(--hover-tint);
      color: var(--text-strong);
    }

    .modal-body {
      padding: 24px;
    }

    .form-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .form-group.full-width {
      grid-column: span 2;
    }

    .form-label {
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--text-muted);
    }

    .form-label span.req {
      color: #ef4444;
    }

    .form-control {
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md);
      padding: 10px 14px;
      color: var(--text-main);
      font-size: 0.88rem;
      font-family: inherit;
      outline: none;
      transition: all 0.2s ease;
    }

    .form-control:focus {
      border-color: var(--blue-accent);
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.3);
    }

    .calculation-callout {
      background: rgba(37, 99, 235, 0.1);
      border: 1px solid rgba(37, 99, 235, 0.3);
      border-radius: var(--radius-md);
      padding: 14px 18px;
      margin-top: 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      grid-column: span 2;
    }

    .calc-item {
      display: flex;
      flex-direction: column;
    }

    .calc-label {
      font-size: 0.74rem;
      color: var(--text-muted);
      text-transform: uppercase;
      font-weight: 600;
    }

    .calc-value {
      font-family: 'Outfit', sans-serif;
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--text-strong);
    }

    .calc-value.due-highlight {
      color: var(--accent-red);
    }

    .modal-footer {
      padding: 18px 24px;
      border-top: 1px solid var(--border-subtle);
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 12px;
      background: var(--bg-surface);
      position: sticky;
      bottom: 0;
    }

    /* Quick Pay Modal specific */
    .quick-pay-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md);
      padding: 16px;
      margin-bottom: 18px;
    }

    .qp-row {
      display: flex;
      justify-content: space-between;
      font-size: 0.85rem;
      padding: 4px 0;
      color: var(--text-muted);
    }
    .qp-row strong {
      color: var(--text-strong);
      font-family: 'Outfit', sans-serif;
    }

    /* Money Receipt Print View */
    .receipt-container {
      background: #ffffff;
      color: #0f172a;
      border-radius: 12px;
      padding: 24px;
      font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .receipt-header {
      text-align: center;
      border-bottom: 2px dashed #cbd5e1;
      padding-bottom: 16px;
      margin-bottom: 16px;
    }

    .receipt-header h2 {
      font-size: 1.35rem;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 1px;
    }

    .receipt-contacts {
      font-size: 0.78rem;
      color: #475569;
      margin-top: 4px;
    }

    .receipt-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      margin: 16px 0;
    }

    .receipt-table td {
      padding: 8px 0;
      border-bottom: 1px solid #f1f5f9;
    }

    .receipt-total-row {
      font-weight: 700;
      font-size: 0.95rem;
      border-top: 2px solid #0f172a;
    }

    /* Toast Notification */
    .toast-container {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .toast {
      background: var(--bg-card);
      border: 1px solid var(--blue-accent);
      border-left: 4px solid var(--blue-glow);
      color: var(--text-main);
      padding: 12px 20px;
      border-radius: var(--radius-md);
      font-size: 0.86rem;
      box-shadow: var(--shadow-card);
      display: flex;
      align-items: center;
      gap: 12px;
      animation: slideInRight 0.25s ease;
    }

    .toast.success {
      border-left-color: #10b981;
    }

    .toast.error {
      border-color: rgba(239, 68, 68, 0.55);
      border-left-color: #ef4444;
    }

    @keyframes slideInRight {
      from { transform: translateX(100%); opacity: 0; }
      to { transform: translateX(0); opacity: 1; }
    }

    /* Responsive */
    @media (max-width: 768px) {
      .header-inner {
        flex-direction: column;
        align-items: flex-start;
      }
      .payment-pills-bar {
        width: 100%;
        justify-content: flex-start;
      }
      .form-grid {
        grid-template-columns: 1fr;
      }
      .form-group.full-width {
        grid-column: span 1;
      }
      .calculation-callout {
        grid-column: span 1;
        flex-direction: column;
        gap: 8px;
        align-items: flex-start;
      }
    }

    /* ==========================================================================
       MASTER TAB NAVIGATION & CASH / BKASH REGISTER STYLES
       ========================================================================== */
    .master-nav-section {
      padding: 20px 0 6px 0;
    }
    .master-nav-tabs {
      display: flex;
      align-items: center;
      gap: 12px;
      border-bottom: 2px solid var(--border-subtle);
      padding-bottom: 14px;
      overflow-x: auto;
    }
    .master-tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 12px 24px;
      border-radius: var(--radius-md);
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.25s ease;
      white-space: nowrap;
      font-family: inherit;
    }
    .master-tab-btn:hover {
      background: var(--bg-card-hover);
      color: var(--text-strong);
      border-color: var(--blue-accent);
      transform: translateY(-1px);
    }
    .master-tab-btn.active {
      background: linear-gradient(135deg, rgba(37, 99, 235, 0.25), rgba(16, 185, 129, 0.2));
      border-color: var(--blue-accent);
      color: var(--text-strong);
      box-shadow: 0 4px 18px rgba(37, 99, 235, 0.35);
    }
    .master-tab-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 3px 10px;
      border-radius: var(--radius-pill);
      font-size: 0.78rem;
      font-weight: 800;
      background: var(--badge-muted-bg);
      color: var(--text-table-head);
    }
    .master-tab-btn.active .master-tab-badge {
      background: var(--blue-accent);
      color: #ffffff;
    }
    .master-tab-badge.green {
      background: rgba(16, 185, 129, 0.2);
      color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .master-tab-badge.pink {
      background: rgba(226, 19, 110, 0.2);
      color: var(--accent-bkash);
      border: 1px solid rgba(226, 19, 110, 0.3);
    }
    .master-tab-badge.orange {
      background: rgba(249, 115, 22, 0.2);
      color: var(--accent-nagad);
      border: 1px solid rgba(249, 115, 22, 0.3);
    }

    /* Cashbook Specific KPI Cards */
    .kpi-card.cash-fund::before { background: linear-gradient(90deg, #10b981, #34d399); }
    .kpi-card.bkash-fund::before { background: linear-gradient(90deg, #e2136e, #ff529c); }
    .kpi-card.rocket-fund::before { background: linear-gradient(90deg, #8b1fa8, #d16ce9); }
    .kpi-card.nagad-fund::before { background: linear-gradient(90deg, #ea580c, #fb923c); }
    .kpi-card.total-vault::before { background: linear-gradient(90deg, #d4af37, #3b82f6); }

    .kpi-card.cash-fund .kpi-icon-wrap { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); }
    .kpi-card.bkash-fund .kpi-icon-wrap { background: rgba(226, 19, 110, 0.15); color: var(--accent-bkash); }
    .kpi-card.rocket-fund .kpi-icon-wrap { background: rgba(139, 31, 168, 0.15); color: var(--accent-rocket); }
    .kpi-card.nagad-fund .kpi-icon-wrap { background: rgba(249, 115, 22, 0.15); color: var(--accent-nagad); }
    .kpi-card.total-vault .kpi-icon-wrap { background: rgba(212, 175, 55, 0.15); color: var(--gold-primary); }

    /* Type radio switcher in modal */
    .type-switcher-group {
      display: flex;
      gap: 12px;
      grid-column: span 2;
    }
    .type-option-wrapper {
      flex: 1;
      position: relative;
    }
    .type-option-input {
      position: absolute;
      opacity: 0;
      width: 0;
      height: 0;
    }
    .type-option-label {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 12px 16px;
      border-radius: var(--radius-md);
      background: var(--bg-card);
      border: 2px solid var(--border-subtle);
      cursor: pointer;
      font-weight: 700;
      font-size: 0.92rem;
      transition: all 0.2s ease;
      color: var(--text-muted);
      user-select: none;
    }
    .type-option-label:hover {
      border-color: var(--blue-accent);
      color: var(--text-strong);
    }
    .type-option-input:checked + .type-option-label.type-in {
      background: rgba(16, 185, 129, 0.18);
      border-color: #10b981;
      color: var(--accent-green);
      box-shadow: 0 0 15px rgba(16, 185, 129, 0.3);
    }
    .type-option-input:checked + .type-option-label.type-out {
      background: rgba(239, 68, 68, 0.18);
      border-color: #ef4444;
      color: var(--accent-red);
      box-shadow: 0 0 15px rgba(239, 68, 68, 0.3);
    }

    /* Cash entry badges in table */
    .entry-type-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      font-size: 0.78rem;
      font-weight: 700;
    }
    .entry-type-badge.type-in {
      background: rgba(16, 185, 129, 0.15);
      color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .entry-type-badge.type-out {
      background: rgba(239, 68, 68, 0.15);
      color: var(--accent-red);
      border: 1px solid rgba(239, 68, 68, 0.3);
    }

    .account-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 11px;
      border-radius: var(--radius-pill);
      font-size: 0.8rem;
      font-weight: 700;
    }
    .account-badge.cash {
      background: rgba(16, 185, 129, 0.15);
      color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .account-badge.bkash {
      background: rgba(226, 19, 110, 0.15);
      color: var(--accent-bkash);
      border: 1px solid rgba(226, 19, 110, 0.3);
    }
    .account-badge.rocket {
      background: rgba(139, 31, 168, 0.15);
      color: var(--accent-rocket);
      border: 1px solid rgba(139, 31, 168, 0.3);
    }
    .account-badge.nagad {
      background: rgba(249, 115, 22, 0.15);
      color: var(--accent-nagad);
      border: 1px solid rgba(249, 115, 22, 0.3);
    }
    .account-badge.bank {
      background: rgba(59, 130, 246, 0.15);
      color: var(--accent-blue);
      border: 1px solid rgba(59, 130, 246, 0.3);
    }


    /* Expense Tracker Styles */
    .kpi-card.exp-total::before { background: linear-gradient(90deg, #ef4444, #f87171); }
    .kpi-card.exp-month::before { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
    .kpi-card.exp-today::before { background: linear-gradient(90deg, #f43f5e, #fb7185); }
    .kpi-card.exp-top::before { background: linear-gradient(90deg, #a855f7, #c084fc); }

    .kpi-card.exp-total .kpi-icon-wrap { background: rgba(239, 68, 68, 0.15); color: var(--accent-red); }
    .kpi-card.exp-month .kpi-icon-wrap { background: rgba(245, 158, 11, 0.15); color: var(--accent-amber); }
    .kpi-card.exp-today .kpi-icon-wrap { background: rgba(244, 63, 94, 0.15); color: var(--accent-rose); }
    .kpi-card.exp-top .kpi-icon-wrap { background: rgba(168, 85, 247, 0.15); color: var(--accent-purple); }

    /* Category Badges */
    .cat-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      font-size: 0.78rem;
      font-weight: 700;
      white-space: nowrap;
    }
    .cat-badge.pkg { background: rgba(59, 130, 246, 0.15); color: var(--accent-blue); border: 1px solid rgba(59, 130, 246, 0.3); }
    .cat-badge.deliv { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); border: 1px solid rgba(16, 185, 129, 0.3); }
    .cat-badge.stock { background: rgba(245, 158, 11, 0.15); color: var(--accent-amber); border: 1px solid rgba(245, 158, 11, 0.3); }
    .cat-badge.ads { background: rgba(226, 19, 110, 0.15); color: var(--accent-bkash); border: 1px solid rgba(226, 19, 110, 0.3); }
    .cat-badge.rent { background: rgba(139, 92, 246, 0.15); color: var(--accent-violet); border: 1px solid rgba(139, 92, 246, 0.3); }
    .cat-badge.util { background: rgba(14, 165, 233, 0.15); color: var(--accent-cyan); border: 1px solid rgba(14, 165, 233, 0.3); }
    .cat-badge.staff { background: rgba(234, 179, 8, 0.15); color: var(--accent-yellow); border: 1px solid rgba(234, 179, 8, 0.3); }
    .cat-badge.tea { background: rgba(249, 115, 22, 0.15); color: var(--accent-orange); border: 1px solid rgba(249, 115, 22, 0.3); }
    .cat-badge.other { background: rgba(148, 163, 184, 0.15); color: var(--text-table-head); border: 1px solid rgba(148, 163, 184, 0.3); }

    .master-tab-badge.red {
      background: rgba(239, 68, 68, 0.2);
      color: var(--accent-red);
      border: 1px solid rgba(239, 68, 68, 0.3);
    }


    /* Partner Fund Styles */
    .kpi-card.partner-dep::before { background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
    .kpi-card.partner-spent::before { background: linear-gradient(90deg, #ef4444, #f87171); }
    .kpi-card.partner-bal::before { background: linear-gradient(90deg, #10b981, #34d399); }
    .kpi-card.partner-status::before { background: linear-gradient(90deg, #3b82f6, #60a5fa); }

    .kpi-card.partner-dep .kpi-icon-wrap { background: rgba(139, 92, 246, 0.15); color: var(--accent-violet); }
    .kpi-card.partner-spent .kpi-icon-wrap { background: rgba(239, 68, 68, 0.15); color: var(--accent-red); }
    .kpi-card.partner-bal .kpi-icon-wrap { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); }
    .kpi-card.partner-status .kpi-icon-wrap { background: rgba(59, 130, 246, 0.15); color: var(--accent-blue); }

    /* Partner Member Grid */
    .partner-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }
    .partner-member-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 16px 18px;
      position: relative;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .partner-member-card:hover {
      border-color: var(--blue-accent);
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
    }
    .partner-member-top {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;
    }
    .partner-avatar {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: linear-gradient(135deg, rgba(139, 92, 246, 0.2), rgba(59, 130, 246, 0.2));
      border: 2px solid var(--blue-accent);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.15rem;
      color: var(--accent-blue);
    }
    .partner-name {
      font-size: 1rem;
      font-weight: 700;
      color: var(--text-main);
    }
    .partner-role {
      font-size: 0.72rem;
      color: var(--text-muted);
    }
    .partner-stats {
      margin-bottom: 12px;
    }
    .partner-stat-val {
      font-family: 'Outfit', sans-serif;
      font-size: 1.4rem;
      font-weight: 800;
      color: var(--accent-green);
    }
    .partner-stat-sub {
      font-size: 0.72rem;
      color: var(--text-muted);
    }
    .partner-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      font-size: 0.8rem;
      font-weight: 700;
    }
    .partner-badge.ifty { background: rgba(59, 130, 246, 0.15); color: var(--accent-blue); border: 1px solid rgba(59, 130, 246, 0.3); }
    .partner-badge.ratul { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); border: 1px solid rgba(16, 185, 129, 0.3); }
    .partner-badge.hasib { background: rgba(245, 158, 11, 0.15); color: var(--accent-amber); border: 1px solid rgba(245, 158, 11, 0.3); }
    .partner-badge.tanjir { background: rgba(226, 19, 110, 0.15); color: var(--accent-bkash); border: 1px solid rgba(226, 19, 110, 0.3); }
    .partner-badge.fund-expense { background: rgba(239, 68, 68, 0.15); color: var(--accent-red); border: 1px solid rgba(239, 68, 68, 0.3); }

    /* Partner WhatsApp Phone Chip & Friday Status Styling */
    .partner-phone-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 8px;
      font-size: 0.72rem;
      font-weight: 600;
      background: rgba(37, 211, 102, 0.1);
      color: #25D366;
      border: 1px solid rgba(37, 211, 102, 0.25);
      border-radius: 20px;
      cursor: pointer;
      transition: all 0.2s ease;
      white-space: nowrap;
    }
    .partner-phone-chip:hover {
      background: rgba(37, 211, 102, 0.22);
      border-color: #25D366;
    }
    .partner-friday-status-pill {
      margin: 10px 0 12px 0;
      padding: 6px 10px;
      border-radius: 8px;
      font-size: 0.78rem;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .partner-friday-status-pill.paid {
      background: rgba(16, 185, 129, 0.15);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.35);
    }
    .partner-friday-status-pill.due {
      background: rgba(239, 68, 68, 0.12);
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.3);
    }
    .partner-card-actions {
      display: flex;
      gap: 8px;
      margin-top: 12px;
    }
    .btn-whatsapp-remind {
      background: #25D366 !important;
      color: #ffffff !important;
      border: none !important;
      font-size: 0.8rem !important;
      font-weight: 600 !important;
      padding: 6px 12px !important;
      border-radius: var(--radius-sm) !important;
      display: inline-flex !important;
      align-items: center !important;
      gap: 6px !important;
      cursor: pointer !important;
      transition: transform 0.15s ease, box-shadow 0.15s ease !important;
      white-space: nowrap;
    }
    .btn-whatsapp-remind:hover {
      background: #20ba59 !important;
      box-shadow: 0 4px 12px rgba(37, 211, 102, 0.4) !important;
      transform: translateY(-1px) !important;
    }

    .master-tab-badge.purple {
      background: rgba(139, 92, 246, 0.2);
      color: var(--accent-purple);
      border: 1px solid rgba(139, 92, 246, 0.3);
    }

    /* ==========================================================================
       INVOICE GENERATOR NAVIGATION PILL & STUDIO WORKSPACE
       ========================================================================== */
    .pay-pill.invoice-nav-pill {
      border-color: rgba(212, 175, 55, 0.55);
      background: linear-gradient(135deg, rgba(37, 99, 235, 0.16), rgba(212, 175, 55, 0.14));
      color: var(--accent-blue);
      font-family: inherit;
    }
    .pay-pill.invoice-nav-pill i {
      color: var(--gold-primary);
    }
    .pay-pill.invoice-nav-pill:hover {
      border-color: var(--gold-primary);
      box-shadow: 0 0 18px rgba(212, 175, 55, 0.28);
    }
    .pay-pill.invoice-nav-pill.active {
      background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
      border-color: var(--gold-primary);
      color: #ffffff;
      box-shadow: 0 4px 16px rgba(37, 99, 235, 0.45);
    }
    .pay-pill.invoice-nav-pill.active i {
      color: #fef08a;
    }
    .pay-pill.invoice-nav-pill.active .copy-chip {
      background: rgba(255, 255, 255, 0.22);
      color: #ffffff;
    }

    .inv-studio-topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      flex-wrap: wrap;
      margin: 18px 0 20px 0;
      padding: 14px 18px;
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow-card);
    }
    .inv-studio-title {
      display: flex;
      align-items: center;
      gap: 10px;
      font-family: 'Outfit', sans-serif;
      font-size: 1.1rem;
      font-weight: 800;
      color: var(--text-strong);
    }
    .inv-studio-title i {
      color: var(--gold-primary);
      font-size: 1.2rem;
    }
    .inv-subtabs {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .inv-builder-grid {
      display: grid;
      grid-template-columns: 1fr 1.06fr;
      gap: 24px;
      align-items: start;
      padding-bottom: 56px;
    }
    @media (max-width: 1160px) {
      .inv-builder-grid {
        grid-template-columns: 1fr;
      }
    }

    .inv-editor-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 20px 22px;
      margin-bottom: 18px;
      box-shadow: var(--shadow-card);
    }
    .inv-card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding-bottom: 12px;
      margin-bottom: 16px;
      border-bottom: 1px solid var(--divider-hairline);
    }
    .inv-card-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1rem;
      font-weight: 700;
      color: var(--text-strong);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .inv-card-title i {
      color: var(--accent-blue);
    }

    .inv-form-row {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 12px;
      margin-bottom: 12px;
    }

    .inv-products-form-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0 8px;
      margin-top: 8px;
    }
    .inv-products-form-table th {
      text-align: left;
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 2px 6px;
    }
    .inv-product-row-form td {
      padding: 4px;
      vertical-align: middle;
    }
    .inv-btn-trash {
      background: rgba(239, 68, 68, 0.12);
      border: 1px solid rgba(239, 68, 68, 0.28);
      color: var(--accent-red);
      width: 34px;
      height: 36px;
      border-radius: 8px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .inv-btn-trash:hover {
      background: #ef4444;
      border-color: #ef4444;
      color: #ffffff;
    }

    .inv-quick-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin: 6px 0 10px 0;
    }
    .inv-quick-chip {
      background: rgba(37, 99, 235, 0.1);
      border: 1px solid rgba(59, 130, 246, 0.28);
      color: var(--accent-blue);
      font-size: 0.74rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: 14px;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .inv-quick-chip:hover {
      background: var(--blue-accent);
      color: #ffffff;
      border-color: var(--blue-accent);
    }

    .inv-pills-group {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 4px;
    }
    .inv-pill-radio {
      position: relative;
      cursor: pointer;
    }
    .inv-pill-radio input {
      position: absolute;
      opacity: 0;
      pointer-events: none;
    }
    .inv-pill-label {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 12px;
      border-radius: var(--radius-sm);
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
      font-size: 0.8rem;
      font-weight: 600;
      transition: all 0.2s ease;
      user-select: none;
    }
    .inv-pill-radio input:checked + .inv-pill-label {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      border-color: var(--blue-glow);
      box-shadow: 0 2px 10px rgba(37, 99, 235, 0.35);
    }
    .inv-pill-radio.gold input:checked + .inv-pill-label {
      background: linear-gradient(135deg, #f59e0b, #d97706);
      color: #ffffff;
      border-color: #fde68a;
    }
    .inv-pill-radio.green input:checked + .inv-pill-label {
      background: linear-gradient(135deg, #10b981, #059669);
      color: #ffffff;
      border-color: #6ee7b7;
    }
    .inv-pill-radio.red input:checked + .inv-pill-label {
      background: linear-gradient(135deg, #ef4444, #dc2626);
      color: #ffffff;
      border-color: #fca5a5;
    }

    .inv-calc-box {
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md);
      padding: 14px 16px;
      margin-top: 14px;
    }
    .inv-calc-line {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 6px;
      font-size: 0.86rem;
      color: var(--text-muted);
    }
    .inv-calc-line.total {
      color: var(--text-strong);
      font-size: 1.05rem;
      font-weight: 800;
      padding-top: 8px;
      margin-top: 8px;
      border-top: 1px dashed var(--border-subtle);
    }
    .inv-calc-line.due {
      color: var(--accent-amber);
      font-weight: 700;
      font-size: 0.96rem;
      margin-bottom: 0;
    }

    .inv-action-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 16px;
    }
    .btn-gold {
      background: linear-gradient(135deg, #d4af37, #b89628);
      color: #081224;
      font-weight: 700;
      box-shadow: 0 4px 14px rgba(212, 175, 55, 0.35);
    }
    .btn-gold:hover {
      background: linear-gradient(135deg, #eab308, #ca8a04);
      transform: translateY(-1px);
    }

    /* RIGHT COLUMN: STICKY LIVE A4 INVOICE PREVIEW */
    .inv-preview-sticky {
      position: sticky;
      top: 90px;
    }
    .inv-preview-controls {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md) var(--radius-md) 0 0;
      padding: 12px 16px;
    }
    .inv-preview-controls-title {
      font-family: 'Outfit', sans-serif;
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--accent-blue);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .inv-preview-wrapper {
      background: var(--bg-surface);
      padding: 18px 14px;
      border: 1px solid var(--border-subtle);
      border-top: none;
      border-radius: 0 0 var(--radius-md) var(--radius-md);
      overflow-x: auto;
      display: flex;
      justify-content: center;
      box-shadow: var(--shadow-card);
    }

    /* THE LUXURY A4 PRINTABLE DOCUMENT (ALWAYS CRISP WHITE PAPER) */
    #inv-preview-container {
      background: #ffffff;
      color: #0f172a;
      width: 100%;
      max-width: 794px;
      min-height: 980px;
      padding: 36px 38px;
      box-shadow: 0 18px 45px rgba(0, 0, 0, 0.28);
      border-radius: 6px;
      font-family: 'Plus Jakarta Sans', sans-serif;
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      overflow: hidden;
      box-sizing: border-box;
      text-align: left;
    }
    .inv-top-bar {
      height: 6px;
      background: linear-gradient(90deg, #1d4ed8 0%, #38bdf8 50%, #d4af37 100%);
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
    }
    .inv-doc-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      padding-bottom: 18px;
      border-bottom: 2px solid #e2e8f0;
    }
    .inv-doc-brand-box {
      display: flex;
      align-items: center;
      gap: 14px;
    }
    .inv-doc-logo {
      width: 76px;
      height: 76px;
      border-radius: 14px;
      object-fit: cover;
      border: 1.5px solid #2563eb;
      box-shadow: 0 4px 14px rgba(29, 78, 216, 0.22);
      background: #000000;
    }
    .inv-doc-brand-info h2 {
      font-family: 'Outfit', sans-serif;
      font-size: 1.7rem;
      font-weight: 800;
      letter-spacing: 0.5px;
      color: #0a1f44;
      line-height: 1.1;
      margin-bottom: 3px;
    }
    .inv-doc-estd {
      font-size: 0.74rem;
      font-weight: 700;
      color: #2563eb;
      letter-spacing: 1.8px;
      text-transform: uppercase;
    }
    .inv-doc-tagline {
      font-size: 0.82rem;
      font-weight: 600;
      color: #b45309;
      margin-top: 3px;
    }
    .inv-doc-meta {
      text-align: right;
    }
    .inv-doc-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1.42rem;
      font-weight: 800;
      letter-spacing: 1px;
      color: #1e3a8a;
      text-transform: uppercase;
      margin-bottom: 5px;
    }
    .inv-num-pill {
      display: inline-block;
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      color: #1d4ed8;
      font-weight: 700;
      font-size: 0.82rem;
      padding: 3px 10px;
      border-radius: 6px;
      margin-bottom: 5px;
    }
    .inv-date-text {
      font-size: 0.8rem;
      color: #64748b;
      font-weight: 500;
    }
    .inv-status-stamp {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.78rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 4px 12px;
      border-radius: 20px;
      margin-top: 7px;
    }
    .inv-status-stamp.paid {
      background: #ecfdf5;
      color: #059669;
      border: 1px solid #a7f3d0;
    }
    .inv-status-stamp.partial {
      background: #fffbeb;
      color: #d97706;
      border: 1px solid #fde68a;
    }
    .inv-status-stamp.unpaid {
      background: #fef2f2;
      color: #dc2626;
      border: 1px solid #fecaca;
    }

    .inv-parties-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
      margin: 18px 0;
    }
    .inv-party-card {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 13px 15px;
    }
    .inv-party-title {
      font-size: 0.72rem;
      font-weight: 800;
      color: #1e40af;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      margin-bottom: 7px;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .inv-party-name {
      font-size: 1rem;
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 4px;
    }
    .inv-party-row {
      font-size: 0.82rem;
      color: #475569;
      margin-bottom: 3px;
      display: flex;
      align-items: flex-start;
      gap: 6px;
      line-height: 1.4;
    }
    .inv-party-row i {
      color: #2563eb;
      margin-top: 3px;
      font-size: 0.76rem;
    }

    .inv-doc-table-wrap {
      margin: 12px 0;
    }
    .inv-doc-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.84rem;
    }
    .inv-doc-table thead th {
      background: #0a1f44;
      color: #ffffff;
      font-family: 'Outfit', sans-serif;
      font-weight: 700;
      font-size: 0.75rem;
      letter-spacing: 0.7px;
      text-transform: uppercase;
      padding: 10px 12px;
      text-align: left;
    }
    .inv-doc-table thead th:first-child { border-radius: 6px 0 0 6px; }
    .inv-doc-table thead th:last-child { border-radius: 0 6px 6px 0; text-align: right; }
    .inv-doc-table tbody tr {
      border-bottom: 1px solid #e2e8f0;
    }
    .inv-doc-table tbody tr:nth-child(even) {
      background: #f8fafc;
    }
    .inv-doc-table tbody td {
      padding: 10px 12px;
      color: #1e293b;
      vertical-align: middle;
    }
    .inv-doc-table tbody td.text-right {
      text-align: right;
      white-space: nowrap;
    }
    .inv-doc-item-name {
      font-weight: 700;
      color: #0f172a;
    }
    .inv-doc-size-badge {
      display: inline-block;
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      color: #1d4ed8;
      font-size: 0.72rem;
      font-weight: 700;
      padding: 1px 7px;
      border-radius: 4px;
    }

    .inv-totals-grid {
      display: grid;
      grid-template-columns: 1.12fr 1fr;
      gap: 18px;
      margin-top: 10px;
      padding-top: 10px;
    }
    .inv-payment-box {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 12px 14px;
    }
    .inv-payment-box h4 {
      font-size: 0.74rem;
      font-weight: 800;
      color: #1e40af;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      margin-bottom: 8px;
    }
    .inv-pay-row {
      display: flex;
      justify-content: space-between;
      font-size: 0.83rem;
      margin-bottom: 5px;
      color: #475569;
    }
    .inv-pay-row strong {
      color: #0f172a;
    }
    .inv-pay-accounts-note {
      margin-top: 8px;
      padding-top: 7px;
      border-top: 1px dashed #cbd5e1;
      font-size: 0.74rem;
      color: #334155;
      font-weight: 600;
    }

    .inv-breakdown-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.86rem;
    }
    .inv-breakdown-table td {
      padding: 4px 8px;
      color: #475569;
    }
    .inv-breakdown-table td.val {
      text-align: right;
      font-weight: 600;
      color: #0f172a;
    }
    .inv-breakdown-table tr.total-row {
      border-top: 2px solid #0f2d5c;
      border-bottom: 2px solid #0f2d5c;
    }
    .inv-breakdown-table tr.total-row td {
      padding: 6px 8px;
      font-family: 'Outfit', sans-serif;
      font-size: 1.06rem;
      font-weight: 800;
      color: #0f2d5c;
    }
    .inv-breakdown-table tr.due-row td {
      padding: 6px 8px;
      font-weight: 800;
      color: #b45309;
      background: #fffbeb;
    }

    .inv-appreciation-banner {
      background: linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%);
      border: 1px solid #bfdbfe;
      border-left: 4px solid #2563eb;
      border-radius: 8px;
      padding: 11px 14px;
      margin: 16px 0 12px 0;
      text-align: center;
    }
    .inv-appreciation-title {
      font-weight: 800;
      color: #1e3a8a;
      font-size: 0.9rem;
      margin-bottom: 3px;
    }
    .inv-appreciation-subtitle {
      font-size: 0.8rem;
      color: #475569;
      font-style: italic;
    }

    .inv-doc-footer {
      border-top: 1.5px solid #e2e8f0;
      padding-top: 12px;
      margin-top: auto;
    }
    .inv-contact-strip {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
      margin-bottom: 8px;
    }
    .inv-contact-badge {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      background: #0a1f44;
      color: #ffffff;
      padding: 5px 14px;
      border-radius: 20px;
      font-size: 0.78rem;
      font-weight: 600;
      border: 1px solid #d4af37;
      text-decoration: none;
    }
    .inv-contact-badge.fb i { color: #60a5fa; }
    .inv-contact-badge.wa i { color: #4ade80; }
    .inv-sign-strip {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      font-size: 0.74rem;
      color: #64748b;
      margin-top: 6px;
    }
    .inv-stamp-box { text-align: right; }
    .inv-sign-line {
      width: 135px;
      border-top: 1px solid #94a3b8;
      margin-bottom: 4px;
      margin-left: auto;
    }

    /* ==========================================================================
       LIGHT (WHITE) MODE SPECIFIC OVERRIDES
       ========================================================================== */
    :root[data-theme="light"] body {
      background: var(--bg-dark);
      background-image:
        radial-gradient(circle at 12% 8%, rgba(37, 99, 235, 0.06) 0%, transparent 40%),
        radial-gradient(circle at 88% 85%, rgba(226, 19, 110, 0.04) 0%, transparent 45%);
      background-attachment: fixed;
    }
    :root[data-theme="light"] .brand-titles h1 {
      background: linear-gradient(135deg, #0f172a 20%, #1d4ed8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    :root[data-theme="light"] .theme-toggle-btn {
      background: #f8fafc;
      color: #1e293b;
      border-color: #cbd5e1;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
    }
    :root[data-theme="light"] .theme-toggle-btn:hover {
      background: #eff6ff;
      color: #1d4ed8;
      border-color: #2563eb;
    }
    :root[data-theme="light"] .master-tab-btn.active {
      background: linear-gradient(135deg, #eff6ff, #ecfdf5);
      color: #1d4ed8;
      border-color: #2563eb;
      box-shadow: 0 4px 14px rgba(37, 99, 235, 0.14);
    }
    :root[data-theme="light"] .filter-pill.active .count-tag {
      background: rgba(255, 255, 255, 0.25);
      color: #ffffff;
    }
    :root[data-theme="light"] .action-btn {
      background: #f8fafc;
      border-color: #cbd5e1;
      color: #475569;
    }
    :root[data-theme="light"] .action-btn:hover {
      background: #eff6ff;
      color: #1d4ed8;
      border-color: #2563eb;
    }
    :root[data-theme="light"] .action-btn.pay:hover {
      background: #10b981;
      border-color: #10b981;
      color: #ffffff;
    }
    :root[data-theme="light"] .action-btn.wa:hover {
      background: #25d366;
      border-color: #25d366;
      color: #ffffff;
    }
    :root[data-theme="light"] .action-btn.del:hover {
      background: #ef4444;
      border-color: #ef4444;
      color: #ffffff;
    }
    :root[data-theme="light"] .ledger-table tbody tr:hover {
      background: rgba(37, 99, 235, 0.045);
    }
    :root[data-theme="light"] .partner-member-card:hover {
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.1);
    }
    :root[data-theme="light"] .partner-phone-chip {
      background: rgba(21, 128, 61, 0.08);
      color: #15803d;
      border-color: rgba(21, 128, 61, 0.25);
    }
    :root[data-theme="light"] .partner-phone-chip:hover {
      background: rgba(21, 128, 61, 0.15);
      border-color: #15803d;
    }
    :root[data-theme="light"] .partner-friday-status-pill.paid {
      color: #047857;
    }
    :root[data-theme="light"] .partner-friday-status-pill.due {
      color: #b91c1c;
    }
    :root[data-theme="light"] .pay-pill:hover {
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.1);
    }


    /* ==========================================================================
       SECURITY GATE, AUTHENTICATION PORTAL & TEAM ACCESS ADMIN UI
       ========================================================================== */
    .header-user-chip {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-pill);
      padding: 6px 12px 6px 8px;
      font-size: 0.78rem;
      color: var(--text-strong);
      max-width: 210px;
    }
    .header-user-avatar {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 0.72rem;
      font-weight: 800;
      flex-shrink: 0;
    }
    .header-user-name {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-weight: 600;
    }
    .header-role-tag {
      font-size: 0.65rem;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 999px;
      background: rgba(212, 175, 55, 0.16);
      color: var(--gold-primary);
      border: 1px solid rgba(212, 175, 55, 0.35);
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }
    .btn-admin-team {
      position: relative;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 8px 13px;
      border-radius: var(--radius-sm);
      border: 1px solid rgba(212, 175, 55, 0.45);
      background: rgba(212, 175, 55, 0.12);
      color: var(--gold-primary);
      font-size: 0.82rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .btn-admin-team:hover {
      background: rgba(212, 175, 55, 0.22);
      transform: translateY(-1px);
    }
    .admin-pending-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 18px;
      height: 18px;
      padding: 0 5px;
      border-radius: 999px;
      background: #ef4444;
      color: #ffffff;
      font-size: 0.7rem;
      font-weight: 800;
    }
    .btn-signout-header {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 8px 12px;
      border-radius: var(--radius-sm);
      border: 1px solid rgba(239, 68, 68, 0.35);
      background: rgba(239, 68, 68, 0.08);
      color: var(--accent-red);
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .btn-signout-header:hover {
      background: rgba(239, 68, 68, 0.18);
      border-color: rgba(239, 68, 68, 0.65);
    }

    #auth-loading-overlay {
      position: fixed;
      inset: 0;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 16px;
      background: var(--bg-dark);
      color: var(--text-strong);
      text-align: center;
      padding: 24px;
    }
    .auth-spinner-ring {
      width: 52px;
      height: 52px;
      border-radius: 50%;
      border: 3px solid rgba(56, 189, 248, 0.2);
      border-top-color: var(--blue-glow);
      border-right-color: var(--gold-primary);
      animation: authSpin 0.85s linear infinite;
    }
    @keyframes authSpin {
      to { transform: rotate(360deg); }
    }

    #auth-gate-screen {
      min-height: 100vh;
      width: 100%;
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      overflow-x: hidden;
      background: #030712;
      color: #f8fafc;
    }

    /* Full-Screen 60fps International Ambient Cinema Video Canvas */
    #auth-cinema-canvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 0;
      pointer-events: none;
    }
    .auth-video-atmosphere {
      position: fixed;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      background:
        radial-gradient(ellipse at 20% 20%, rgba(37, 99, 235, 0.22) 0%, transparent 52%),
        radial-gradient(ellipse at 82% 78%, rgba(212, 175, 55, 0.16) 0%, transparent 50%),
        radial-gradient(circle at 50% 50%, transparent 32%, rgba(2, 6, 23, 0.72) 100%);
    }
    .auth-video-scanlines {
      position: fixed;
      inset: 0;
      z-index: 2;
      pointer-events: none;
      opacity: 0.22;
      background-image: linear-gradient(to bottom, rgba(255, 255, 255, 0.025) 1px, transparent 1px);
      background-size: 100% 4px;
    }

    /* Floating International Header Navigation over Cinema Video */
    .auth-stage-wrapper {
      position: relative;
      z-index: 10;
      min-height: 100vh;
      width: 100%;
      max-width: 1280px;
      margin: 0 auto;
      padding: 24px 28px 34px 28px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .auth-stage-navbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      flex-wrap: wrap;
      padding: 12px 18px;
      border-radius: 18px;
      background: rgba(8, 16, 36, 0.52);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.1);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    .auth-nav-brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .auth-nav-logo {
      width: 42px;
      height: 42px;
      border-radius: 11px;
      border: 1.5px solid rgba(212, 175, 55, 0.7);
      object-fit: cover;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45);
    }
    .auth-nav-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1.18rem;
      font-weight: 800;
      letter-spacing: 0.04em;
      color: #ffffff;
      line-height: 1.1;
    }
    .auth-nav-sub {
      font-size: 0.72rem;
      color: #93c5fd;
      font-weight: 600;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }
    .auth-nav-controls {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .auth-nav-trigger-btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 16px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s ease;
      border: 1px solid rgba(255, 255, 255, 0.16);
      background: rgba(255, 255, 255, 0.08);
      color: #ffffff;
    }
    .auth-nav-trigger-btn:hover {
      background: rgba(255, 255, 255, 0.16);
      transform: translateY(-1px);
    }
    .auth-nav-trigger-btn.primary {
      background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
      border-color: rgba(96, 165, 250, 0.55);
      box-shadow: 0 4px 16px rgba(37, 99, 235, 0.45);
    }
    .auth-nav-trigger-btn.primary:hover {
      box-shadow: 0 6px 22px rgba(59, 130, 246, 0.6);
    }

    /* Atmospheric Hero Showcase behind Popup */
    .auth-hero-center {
      max-width: 680px;
      margin: auto;
      text-align: center;
      padding: 36px 16px;
    }
    .auth-live-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.35);
      color: #6ee7b7;
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      margin-bottom: 18px;
    }
    .auth-live-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 10px #10b981;
      animation: pulseBeacon 1.6s infinite;
    }
    @keyframes pulseBeacon {
      0%, 100% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.45); opacity: 0.65; }
    }
    .auth-hero-headline {
      font-family: 'Outfit', sans-serif;
      font-size: clamp(2.1rem, 4.4vw, 3.35rem);
      font-weight: 800;
      line-height: 1.12;
      letter-spacing: -0.02em;
      margin-bottom: 14px;
      background: linear-gradient(135deg, #ffffff 15%, #93c5fd 60%, #fde68a 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .auth-hero-tagline {
      font-size: 1rem;
      line-height: 1.6;
      color: #cbd5e1;
      margin-bottom: 26px;
    }
    .auth-hero-cta-row {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      flex-wrap: wrap;
    }
    .auth-stage-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      flex-wrap: wrap;
      font-size: 0.78rem;
      color: #94a3b8;
    }
    .auth-stage-badges {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .auth-mini-glass-chip {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(15, 23, 42, 0.55);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #e2e8f0;
      font-size: 0.76rem;
      font-weight: 600;
      backdrop-filter: blur(8px);
    }
    .auth-mini-glass-chip i {
      color: #fbbf24;
    }

    /* Elevated Frosted-Glass Login Pop-Up Modal over Video Backdrop */
    .auth-popup-overlay {
      position: fixed;
      inset: 0;
      z-index: 40;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 18px;
      background: rgba(2, 6, 23, 0.34);
      backdrop-filter: blur(2.5px);
      -webkit-backdrop-filter: blur(2.5px);
    }
    .auth-popup-overlay.active {
      display: flex;
    }
    .auth-popup-card {
      width: 100%;
      max-width: 468px;
      max-height: calc(100vh - 36px);
      overflow-y: auto;
      position: relative;
      border-radius: 24px;
      padding: 26px 28px 24px 28px;
      background: rgba(9, 19, 39, 0.84);
      backdrop-filter: blur(24px) saturate(160%);
      -webkit-backdrop-filter: blur(24px) saturate(160%);
      border: 1px solid rgba(96, 165, 250, 0.28);
      box-shadow:
        0 30px 70px -12px rgba(0, 0, 0, 0.75),
        0 0 42px rgba(37, 99, 235, 0.22),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);
      animation: authPopupSpring 0.34s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .auth-popup-card::before {
      content: "";
      position: absolute;
      top: 0;
      left: 24px;
      right: 24px;
      height: 2px;
      border-radius: 999px;
      background: linear-gradient(90deg, transparent, #38bdf8, #d4af37, transparent);
    }
    @keyframes authPopupSpring {
      from {
        opacity: 0;
        transform: scale(0.92) translateY(20px);
      }
      to {
        opacity: 1;
        transform: scale(1) translateY(0);
      }
    }
    .auth-popup-card::-webkit-scrollbar {
      width: 5px;
    }
    .auth-popup-card::-webkit-scrollbar-thumb {
      background: rgba(148, 163, 184, 0.3);
      border-radius: 999px;
    }
    .auth-popup-topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 16px;
    }
    .auth-popup-brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .auth-popup-logo {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      border: 1.5px solid rgba(212, 175, 55, 0.7);
      object-fit: cover;
    }
    .auth-popup-close {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid var(--border-subtle);
      background: rgba(255, 255, 255, 0.06);
      color: var(--text-muted);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 1.15rem;
      line-height: 1;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .auth-popup-close:hover {
      background: rgba(239, 68, 68, 0.16);
      color: var(--accent-red);
      border-color: rgba(239, 68, 68, 0.4);
    }
    #popup-theme-toggle-btn:hover {
      background: rgba(56, 189, 248, 0.16);
      color: var(--gold-primary);
      border-color: rgba(56, 189, 248, 0.45);
    }
    .auth-tabs {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      padding: 5px;
      background: var(--bg-input);
      border: 1px solid var(--border-subtle);
      border-radius: 12px;
      margin-bottom: 16px;
    }
    .auth-tab-btn {
      padding: 9px 14px;
      border: none;
      border-radius: 9px;
      background: transparent;
      color: var(--text-muted);
      font-family: 'Outfit', sans-serif;
      font-size: 0.9rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .auth-tab-btn.active {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
    }
    .auth-panel-heading {
      font-family: 'Outfit', sans-serif;
      font-size: 1.32rem;
      font-weight: 800;
      color: var(--text-strong);
      margin-bottom: 3px;
    }
    .auth-panel-sub {
      font-size: 0.82rem;
      color: var(--text-muted);
      margin-bottom: 14px;
    }
    .auth-alert {
      display: none;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 0.8rem;
      line-height: 1.45;
      margin-bottom: 14px;
      border: 1px solid transparent;
    }
    .auth-alert.show { display: flex; }
    .auth-alert.error {
      background: rgba(239, 68, 68, 0.12);
      border-color: rgba(239, 68, 68, 0.35);
      color: var(--accent-red);
    }
    .auth-alert.success {
      background: rgba(16, 185, 129, 0.12);
      border-color: rgba(16, 185, 129, 0.35);
      color: var(--accent-green);
    }
    .auth-alert.info {
      background: rgba(56, 189, 248, 0.12);
      border-color: rgba(56, 189, 248, 0.35);
      color: var(--accent-cyan);
    }
    .auth-input-wrap {
      position: relative;
      display: flex;
      align-items: center;
    }
    .auth-input-wrap .form-control {
      padding-left: 38px;
      padding-right: 40px;
      width: 100%;
    }
    .auth-input-icon {
      position: absolute;
      left: 13px;
      color: var(--text-dim);
      font-size: 0.86rem;
      pointer-events: none;
    }
    .auth-eye-btn {
      position: absolute;
      right: 10px;
      border: none;
      background: transparent;
      color: var(--text-muted);
      cursor: pointer;
      padding: 6px;
      font-size: 0.86rem;
    }
    .auth-eye-btn:hover {
      color: var(--text-strong);
    }

    .pwd-policy-box {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 9px 11px;
      margin-top: 8px;
      margin-bottom: 10px;
    }
    .pwd-strength-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.72rem;
      font-weight: 700;
      margin-bottom: 6px;
      color: var(--text-muted);
    }
    .pwd-strength-track {
      height: 5px;
      border-radius: 999px;
      background: var(--progress-track-bg);
      overflow: hidden;
      margin-bottom: 8px;
    }
    .pwd-strength-fill {
      height: 100%;
      width: 0%;
      border-radius: 999px;
      transition: width 0.25s ease, background 0.25s ease;
    }
    .pwd-rules-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 4px 10px;
    }
    .pwd-rule-item {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 0.72rem;
      color: var(--text-dim);
      transition: color 0.2s ease;
    }
    .pwd-rule-item.valid {
      color: var(--accent-green);
      font-weight: 600;
    }
    .pwd-rule-item.invalid {
      color: var(--text-dim);
    }
    .auth-submit-btn {
      width: 100%;
      justify-content: center;
      padding: 11px 16px;
      font-size: 0.92rem;
      font-weight: 700;
      margin-top: 4px;
    }
    .auth-divider {
      display: flex;
      align-items: center;
      gap: 12px;
      margin: 14px 0;
      color: var(--text-dim);
      font-size: 0.7rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }
    .auth-divider::before,
    .auth-divider::after {
      content: "";
      flex: 1;
      height: 1px;
      background: var(--divider-hairline);
    }
    .auth-google-btn {
      width: 100%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 10px 16px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-subtle);
      background: var(--bg-card);
      color: var(--text-strong);
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .auth-google-btn:hover {
      border-color: var(--blue-accent);
      background: var(--bg-card-hover);
      transform: translateY(-1px);
    }
    .auth-row-between {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 6px 0 12px 0;
      font-size: 0.78rem;
    }
    .auth-link-btn {
      border: none;
      background: transparent;
      color: var(--accent-blue);
      font-weight: 600;
      font-size: 0.8rem;
      cursor: pointer;
      padding: 0;
    }
    .auth-link-btn:hover {
      text-decoration: underline;
    }
    .auth-status-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 14px;
      padding: 18px;
      text-align: center;
      margin-bottom: 14px;
    }
    .auth-status-badge-icon {
      width: 52px;
      height: 52px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 1.35rem;
      margin-bottom: 10px;
    }
    .auth-status-badge-icon.verify {
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent-cyan);
      border: 1px solid rgba(56, 189, 248, 0.35);
    }
    .auth-status-badge-icon.pending {
      background: rgba(245, 158, 11, 0.14);
      color: var(--accent-amber);
      border: 1px solid rgba(245, 158, 11, 0.35);
    }

    @media (max-width: 600px) {
      .auth-stage-wrapper {
        padding: 14px 14px 20px 14px;
      }
      .auth-popup-card {
        padding: 20px 18px;
        border-radius: 18px;
      }
    }

    /* Team Access Modal cards */
    .team-section-title {
      font-size: 0.84rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--text-muted);
      margin: 14px 0 10px 0;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .team-member-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      padding: 12px 14px;
      border-radius: 12px;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      margin-bottom: 10px;
    }
    .team-member-info {
      display: flex;
      flex-direction: column;
      gap: 3px;
      min-width: 200px;
    }
    .team-member-name {
      font-weight: 700;
      font-size: 0.92rem;
      color: var(--text-strong);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .team-member-meta {
      font-size: 0.78rem;
      color: var(--text-muted);
    }
    .team-empty-note {
      padding: 14px;
      border-radius: 10px;
      background: var(--bg-input);
      border: 1px dashed var(--border-subtle);
      color: var(--text-muted);
      font-size: 0.82rem;
      text-align: center;
    }

    :root[data-theme="light"] #auth-gate-screen {
      background: #e2e8f0;
      color: #0f172a;
    }
    :root[data-theme="light"] .auth-video-atmosphere {
      background:
        radial-gradient(ellipse at 20% 20%, rgba(37, 99, 235, 0.14) 0%, transparent 52%),
        radial-gradient(ellipse at 82% 78%, rgba(212, 175, 55, 0.14) 0%, transparent 50%),
        linear-gradient(180deg, rgba(241, 245, 249, 0.45) 0%, rgba(226, 232, 240, 0.65) 100%);
    }
    :root[data-theme="light"] .auth-stage-navbar {
      background: rgba(255, 255, 255, 0.78);
      border-color: rgba(148, 163, 184, 0.4);
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }
    :root[data-theme="light"] .auth-nav-title {
      color: #0f172a;
    }
    :root[data-theme="light"] .auth-nav-sub {
      color: #1d4ed8;
    }
    :root[data-theme="light"] .auth-nav-trigger-btn {
      color: #0f172a;
      background: rgba(248, 250, 252, 0.9);
      border-color: #cbd5e1;
    }
    :root[data-theme="light"] .auth-nav-trigger-btn.primary {
      color: #ffffff;
    }
    :root[data-theme="light"] .auth-hero-headline {
      background: linear-gradient(135deg, #0f172a 15%, #1d4ed8 65%, #b45309 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    :root[data-theme="light"] .auth-hero-tagline {
      color: #334155;
    }
    :root[data-theme="light"] .auth-live-pill {
      background: rgba(5, 150, 105, 0.12);
      border-color: rgba(5, 150, 105, 0.35);
      color: #047857;
    }
    :root[data-theme="light"] .auth-mini-glass-chip {
      background: rgba(255, 255, 255, 0.78);
      border-color: #cbd5e1;
      color: #1e293b;
    }
    :root[data-theme="light"] .auth-popup-overlay {
      background: rgba(15, 23, 42, 0.34);
    }
    :root[data-theme="light"] .auth-popup-card {
      background: rgba(255, 255, 255, 0.92);
      border-color: rgba(37, 99, 235, 0.25);
      box-shadow: 0 28px 65px -10px rgba(15, 23, 42, 0.22);
    }


    /* ==========================================================================
       SELECTIVE AMOUNT PRIVACY ("TAP TO VIEW BALANCE")
       ========================================================================== */
    .privacy-toggle-pill {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 8px 13px;
      border-radius: var(--radius-pill);
      border: 1px solid rgba(245, 158, 11, 0.42);
      background: rgba(245, 158, 11, 0.12);
      color: var(--accent-amber);
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s ease;
      white-space: nowrap;
    }
    .privacy-toggle-pill:hover {
      background: rgba(245, 158, 11, 0.2);
      transform: translateY(-1px);
    }
    .privacy-toggle-pill.revealed {
      border-color: rgba(16, 185, 129, 0.45);
      background: rgba(16, 185, 129, 0.12);
      color: var(--accent-green);
    }
    .privacy-toggle-pill.revealed:hover {
      background: rgba(16, 185, 129, 0.2);
    }

    #nav-badge-cash-net, #nav-badge-bkash-net, #nav-badge-expense-total, #nav-badge-partner-balance {
      transition: all 0.2s ease;
    }
    .kpi-card.privacy-kpi {
      cursor: pointer;
      user-select: none;
      -webkit-tap-highlight-color: transparent;
    }
    .kpi-card.privacy-kpi:hover {
      border-color: rgba(56, 189, 248, 0.45);
    }

    .privacy-amount-wrap {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .amount-mask-pill {
      display: none;
      align-items: center;
      gap: 10px;
      padding: 4px 12px 4px 10px;
      border-radius: 12px;
      background: rgba(148, 163, 184, 0.12);
      border: 1px dashed rgba(148, 163, 184, 0.35);
      transition: all 0.2s ease;
    }
    .kpi-card.privacy-kpi:hover .amount-mask-pill {
      border-color: rgba(56, 189, 248, 0.55);
      background: rgba(37, 99, 235, 0.14);
    }
    .mask-dots {
      font-family: 'Outfit', sans-serif;
      font-size: 1.5rem;
      font-weight: 800;
      letter-spacing: 0.14em;
      color: var(--text-strong);
      line-height: 1.1;
    }
    .mask-tap-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 0.7rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      padding: 3px 8px;
      border-radius: 999px;
      background: rgba(37, 99, 235, 0.2);
      color: var(--accent-cyan);
      border: 1px solid rgba(56, 189, 248, 0.35);
    }
    .amount-hide-hint {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 0.68rem;
      font-weight: 600;
      color: var(--text-dim);
      padding: 2px 7px;
      border-radius: 999px;
      background: rgba(148, 163, 184, 0.1);
      border: 1px solid var(--border-subtle);
      vertical-align: middle;
    }

    /* When shell has .privacy-locked AND card is not individually .amount-revealed */
    #app-protected-shell.privacy-locked .kpi-card.privacy-kpi:not(.amount-revealed) .amount-real-wrap {
      display: none;
    }
    #app-protected-shell.privacy-locked .kpi-card.privacy-kpi:not(.amount-revealed) .amount-mask-pill {
      display: inline-flex;
    }
    #app-protected-shell.privacy-locked .kpi-card.privacy-kpi:not(.amount-revealed) .privacy-sub-amount {
      filter: blur(6px);
      opacity: 0.55;
      transition: filter 0.25s ease, opacity 0.25s ease;
    }
    .kpi-card.privacy-kpi.amount-revealed .privacy-sub-amount,
    #app-protected-shell:not(.privacy-locked) .privacy-sub-amount {
      filter: none;
      opacity: 1;
      transition: filter 0.25s ease, opacity 0.25s ease;
    }
    #app-protected-shell:not(.privacy-locked) .kpi-card.privacy-kpi .amount-hide-hint {
      display: none;
    }

    :root[data-theme="light"] .privacy-toggle-pill {
      background: rgba(245, 158, 11, 0.14);
      color: #b45309;
      border-color: rgba(217, 119, 6, 0.4);
    }
    :root[data-theme="light"] .privacy-toggle-pill.revealed {
      background: rgba(16, 185, 129, 0.14);
      color: #047857;
      border-color: rgba(5, 150, 105, 0.4);
    }
    :root[data-theme="light"] .amount-mask-pill {
      background: rgba(15, 23, 42, 0.05);
      border-color: rgba(100, 116, 139, 0.35);
    }
    :root[data-theme="light"] .mask-tap-chip {
      background: rgba(37, 99, 235, 0.1);
      color: #1d4ed8;
      border-color: rgba(37, 99, 235, 0.28);
    }


    /* ==========================================================================
       STEADFAST COURIER AUTO-BOOKING & TRACKING STYLES
       ========================================================================== */
    .btn-steadfast {
      background: linear-gradient(135deg, #0d9488 0%, #059669 100%);
      color: #ffffff;
      border: 1px solid rgba(52, 211, 153, 0.45);
      box-shadow: 0 4px 14px rgba(13, 148, 136, 0.35);
    }
    .btn-steadfast:hover {
      background: linear-gradient(135deg, #0f766e 0%, #047857 100%);
      transform: translateY(-1px);
      box-shadow: 0 6px 18px rgba(13, 148, 136, 0.45);
    }
    .btn-steadfast:disabled {
      opacity: 0.65;
      cursor: not-allowed;
      transform: none;
    }
    .sf-conn-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #f59e0b;
      box-shadow: 0 0 8px rgba(245, 158, 11, 0.6);
      display: inline-block;
    }
    .sf-conn-dot.connected {
      background: #10b981;
      box-shadow: 0 0 8px rgba(16, 185, 129, 0.7);
    }
    .sf-dispatch-strip {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
      padding: 11px 13px;
      border-radius: 11px;
      background: rgba(13, 148, 136, 0.08);
      border: 1px solid rgba(13, 148, 136, 0.28);
      margin-bottom: 12px;
      font-size: 0.8rem;
    }
    .sf-dispatch-strip.booked {
      background: rgba(16, 185, 129, 0.12);
      border-color: rgba(16, 185, 129, 0.38);
    }
    .sf-dispatch-left {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      color: var(--text-strong);
      font-weight: 600;
    }
    .sf-auto-label {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
      user-select: none;
    }
    .sf-auto-label input[type="checkbox"] {
      accent-color: #10b981;
      width: 15px;
      height: 15px;
      cursor: pointer;
    }
    .sf-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 0.72rem;
      font-weight: 700;
      white-space: nowrap;
    }
    .sf-badge.booked {
      background: rgba(16, 185, 129, 0.16);
      color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.35);
    }
    .sf-badge.pending {
      background: rgba(245, 158, 11, 0.16);
      color: var(--accent-amber);
      border: 1px solid rgba(245, 158, 11, 0.35);
    }
    .sf-badge.unbooked {
      background: rgba(148, 163, 184, 0.14);
      color: var(--text-muted);
      border: 1px solid var(--border-subtle);
    }
    .sf-badge.err {
      background: rgba(239, 68, 68, 0.15);
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.35);
    }
    .sf-badge.clickable {
      cursor: pointer;
      transition: transform 0.12s ease, opacity 0.12s ease;
    }
    .sf-badge.clickable:hover {
      opacity: 0.9;
      transform: translateY(-1px);
    }
    .btn-whatsapp-remind.sf-compact {
      padding: 4px 10px !important;
      font-size: 0.74rem !important;
      gap: 5px !important;
    }
    .sf-hidden {
      display: none !important;
    }
    .sf-code-box {
      width: 100%;
      min-height: 120px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.74rem;
      padding: 10px;
      border-radius: 10px;
      background: var(--bg-input);
      color: var(--text-main);
      border: 1px solid var(--border-subtle);
      resize: vertical;
    }
    :root[data-theme="light"] .sf-dispatch-strip {
      background: rgba(13, 148, 136, 0.06);
      border-color: rgba(13, 148, 136, 0.28);
    }
    :root[data-theme="light"] .sf-dispatch-strip.booked {
      background: rgba(16, 185, 129, 0.09);
      border-color: rgba(5, 150, 105, 0.35);
    }

    /* === Enhanced UI Animations === */
    @keyframes oeFadeSlideUp {
      from {
        opacity: 0;
        transform: translateY(14px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }
    @keyframes oeSoftFloat {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-3px); }
    }
    @keyframes oeBookedPop {
      0% { transform: scale(0.97); opacity: 0.7; }
      60% { transform: scale(1.015); }
      100% { transform: scale(1); opacity: 1; }
    }
    @keyframes oeSheen {
      0% { left: -75%; }
      100% { left: 125%; }
    }

    .tab-content.active,
    .view-section.active {
      animation: oeFadeSlideUp 0.36s cubic-bezier(0.16, 1, 0.3, 1) both;
    }
    .stat-card {
      transition: transform 0.26s cubic-bezier(0.16, 1, 0.3, 1),
                  box-shadow 0.26s ease,
                  border-color 0.26s ease !important;
      animation: oeFadeSlideUp 0.4s cubic-bezier(0.16, 1, 0.3, 1) both;
    }
    .stat-card:nth-child(1) { animation-delay: 0.03s; }
    .stat-card:nth-child(2) { animation-delay: 0.08s; }
    .stat-card:nth-child(3) { animation-delay: 0.13s; }
    .stat-card:nth-child(4) { animation-delay: 0.18s; }
    .stat-card:hover {
      transform: translateY(-4px) scale(1.01);
      box-shadow: 0 14px 28px -10px rgba(16, 185, 129, 0.22);
    }

    .card, .panel, .section-card {
      transition: box-shadow 0.25s ease, border-color 0.25s ease;
    }

    .btn, button {
      transition: transform 0.16s cubic-bezier(0.16, 1, 0.3, 1),
                  box-shadow 0.2s ease,
                  background-color 0.2s ease,
                  border-color 0.2s ease;
    }
    .btn:active, button:active {
      transform: scale(0.97);
    }
    .btn-primary, .btn-teal, .btn-emerald {
      position: relative;
      overflow: hidden;
    }
    .btn-primary::after, .btn-teal::after, .btn-emerald::after {
      content: "";
      position: absolute;
      top: 0;
      left: -75%;
      width: 50%;
      height: 100%;
      background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.22), transparent);
      transform: skewX(-20deg);
      pointer-events: none;
    }
    .btn-primary:hover::after, .btn-teal:hover::after, .btn-emerald:hover::after {
      animation: oeSheen 0.65s ease;
    }

    tbody tr {
      transition: background-color 0.18s ease, transform 0.18s ease;
    }
    tbody tr:hover {
      transform: translateX(2px);
    }

    .sf-dispatch-strip.booked {
      animation: oeBookedPop 0.38s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    .brand-logo, .logo-badge {
      animation: oeSoftFloat 3.6s ease-in-out infinite;
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
      }
    }

    /* === Mobile-Friendly Responsive Layout (Phones Only <= 768px) === */
    @media (max-width: 768px) {
      html, body {
        overflow-x: hidden;
      }
      .container {
        padding: 10px 12px 24px !important;
      }
      .top-header, .header-inner {
        padding: 10px 12px !important;
        gap: 8px !important;
      }
      .header-actions {
        width: 100%;
        justify-content: flex-end;
        flex-wrap: wrap;
        gap: 6px !important;
      }
      .payment-pills-bar {
        width: 100%;
        justify-content: flex-start;
      }
      #business-summary-widget {
        padding: 10px 12px !important;
        gap: 8px !important;
      }
      #bd-clock-bar {
        width: 100%;
        font-size: 0.76rem !important;
      }
      .master-nav-tabs {
        display: flex !important;
        flex-wrap: nowrap !important;
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none;
        gap: 8px !important;
        padding-bottom: 4px;
      }
      .master-nav-tabs::-webkit-scrollbar {
        display: none;
      }
      .master-tab-btn {
        flex: 0 0 auto !important;
        white-space: nowrap !important;
        padding: 9px 13px !important;
        font-size: 0.82rem !important;
      }
      .kpi-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 10px !important;
      }
      .kpi-card {
        padding: 12px !important;
      }
      .kpi-value {
        font-size: 1.12rem !important;
      }
      .kpi-title {
        font-size: 0.72rem !important;
      }
      .toolbar-top-row {
        flex-direction: column !important;
        align-items: stretch !important;
        gap: 10px !important;
      }
      .search-input-wrap {
        width: 100% !important;
        max-width: 100% !important;
      }
      .toolbar-actions {
        width: 100%;
        flex-wrap: wrap !important;
        gap: 6px !important;
      }
      .toolbar-actions .btn {
        flex: 1 1 auto;
        justify-content: center;
        font-size: 0.78rem !important;
        padding: 8px 10px !important;
      }
      .status-filter-pills {
        display: flex !important;
        flex-wrap: nowrap !important;
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none;
        gap: 6px !important;
      }
      .status-filter-pills::-webkit-scrollbar {
        display: none;
      }
      .filter-pill {
        flex: 0 0 auto !important;
        white-space: nowrap !important;
      }
      #monthly-profit-chart {
        grid-template-columns: repeat(6, minmax(46px, 1fr)) !important;
        overflow-x: auto !important;
      }
      #profit-cards-grid {
        grid-template-columns: 1fr !important;
      }
      .modal-box {
        width: 95vw !important;
        max-width: 95vw !important;
        margin: 10px auto !important;
      }
      input, select, textarea {
        font-size: 16px !important;
      }
    }

  </style>
  <script>
    (function() {
      try {
        const savedTheme = localStorage.getItem('offside_theme_v1');
        if (savedTheme === 'light' || savedTheme === 'dark') {
          document.documentElement.setAttribute('data-theme', savedTheme);
        }
      } catch (e) {}
    })();
  </script>
</head>
<body>

  <!-- Security Session Loading Screen -->
  <div id="auth-loading-overlay">
    <div class="auth-spinner-ring"></div>
    <div style="font-family: 'Outfit', sans-serif; font-size: 1.1rem; font-weight: 700;">Verifying Member Access...</div>
    <div style="font-size: 0.82rem; color: var(--text-muted);">Offside Exports Cloud Security Gate</div>
  </div>

  <!-- Member-Only Authentication Gate Screen with International Cinema Video Backdrop + Pop-Up -->
  <section id="auth-gate-screen" style="display: none;">
    <!-- 60fps International Ambient Motion Video Backdrop -->
    <canvas id="auth-cinema-canvas" aria-hidden="true"></canvas>
    <div class="auth-video-atmosphere" aria-hidden="true"></div>
    <div class="auth-video-scanlines" aria-hidden="true"></div>

    <!-- Ambient Stage Behind Pop-Up -->
    <div class="auth-stage-wrapper">
      <nav class="auth-stage-navbar">
        <div class="auth-nav-brand">
          <img src="__LOGO_DATA__" alt="Offside Exports Logo" class="auth-nav-logo">
          <div>
            <div class="auth-nav-title">OFFSIDE EXPORTS</div>
            <div class="auth-nav-sub">ESTD 2026 &bull; Wear Confidence, Wear Offside</div>
          </div>
        </div>

        <div class="auth-nav-controls">
          <button type="button" class="theme-toggle-btn" id="auth-theme-toggle-btn" onclick="toggleTheme()" title="Switch Light / Dark Mode" aria-label="Toggle Light or Dark theme">
            <i class="fa-solid fa-sun" id="auth-theme-toggle-icon"></i>
          </button>
          <button type="button" class="auth-nav-trigger-btn primary" onclick="openAuthPopup('signin')">
            <i class="fa-solid fa-right-to-bracket"></i>
            <span>Sign In</span>
          </button>
          <button type="button" class="auth-nav-trigger-btn" onclick="openAuthPopup('signup')">
            <i class="fa-solid fa-user-plus"></i>
            <span>Sign Up</span>
          </button>
        </div>
      </nav>

      <div class="auth-hero-center">
        <div class="auth-live-pill">
          <span class="auth-live-dot"></span>
          <span>OFFSIDE EXPORTS &bull; ESTD 2026</span>
        </div>
        <h1 class="auth-hero-headline">Wear Confidence, Wear Offside.</h1>
        <p class="auth-hero-tagline">
          Export-grade streetwear &amp; signature apparel — heavyweight oversized tees, drop shoulders, pique polos, hoodies &amp; denim crafted by Offside Exports.
        </p>
        <div class="auth-hero-cta-row">
          <button type="button" class="auth-nav-trigger-btn primary" style="padding: 13px 26px; font-size: 0.94rem;" onclick="openAuthPopup('signin')">
            <i class="fa-solid fa-right-to-bracket"></i>
            <span>Member Sign In</span>
          </button>
          <button type="button" class="auth-nav-trigger-btn" style="padding: 13px 24px; font-size: 0.94rem;" onclick="openAuthPopup('signup')">
            <i class="fa-solid fa-user-plus"></i>
            <span>Join Team / Sign Up</span>
          </button>
        </div>
      </div>

      <footer class="auth-stage-footer">
        <div class="auth-stage-badges">
          <span class="auth-mini-glass-chip"><i class="fa-solid fa-shirt"></i> Oversized Tees &amp; Drop Shoulders</span>
          <span class="auth-mini-glass-chip"><i class="fa-solid fa-tags"></i> Polos, Hoodies &amp; Denim</span>
          <span class="auth-mini-glass-chip"><i class="fa-solid fa-mobile-screen"></i> bKash: 01834093932</span>
          <span class="auth-mini-glass-chip"><i class="fa-solid fa-bolt"></i> Rocket: 018927170930</span>
          <a href="https://wa.me/8801892717093" target="_blank" class="auth-mini-glass-chip" style="text-decoration: none;"><i class="fa-brands fa-whatsapp" style="color: #25d366;"></i> WhatsApp: 01892717093</a>
        </div>
        <div>OFFSIDE EXPORTS &bull; Wear Confidence, Wear Offside</div>
      </footer>
    </div>

    <!-- Frosted-Glass Floating Pop-Up Modal -->
    <div class="auth-popup-overlay active" id="auth-popup-overlay" onclick="handleAuthBackdropClick(event)">
      <div class="auth-popup-card" role="dialog" aria-modal="true" aria-labelledby="auth-popup-title">
        <div class="auth-popup-topbar">
          <div class="auth-popup-brand">
            <img src="__LOGO_DATA__" alt="Offside Exports" class="auth-popup-logo">
            <div>
              <div id="auth-popup-title" style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 0.95rem; color: var(--text-strong); line-height: 1.15;">OFFSIDE EXPORTS</div>
              <div style="font-size: 0.7rem; color: var(--text-muted); font-weight: 600;">Member Security Gateway</div>
            </div>
          </div>
          <div style="display: flex; align-items: center; gap: 8px;">
            <button type="button" class="auth-popup-close" id="popup-theme-toggle-btn" onclick="toggleTheme()" title="Switch Light / Dark Mode" aria-label="Toggle Light or Dark theme" style="font-size: 0.88rem;">
              <i class="fa-solid fa-sun" id="popup-theme-toggle-icon"></i>
            </button>
            <button type="button" class="auth-popup-close" id="auth-popup-close-btn" onclick="closeAuthPopup()" title="Minimize to view showcase">&times;</button>
          </div>
        </div>

        <div class="auth-tabs" id="auth-mode-tabs">
          <button type="button" class="auth-tab-btn active" id="auth-tab-signin" onclick="switchAuthView('signin')">Sign In</button>
          <button type="button" class="auth-tab-btn" id="auth-tab-signup" onclick="switchAuthView('signup')">Sign Up</button>
        </div>

        <div class="auth-alert" id="auth-alert-box">
          <i class="fa-solid fa-circle-info" id="auth-alert-icon"></i>
          <span id="auth-alert-text"></span>
        </div>

        <!-- PANEL 1: SIGN IN -->
        <div id="auth-panel-signin">
          <h2 class="auth-panel-heading">Welcome Back</h2>
          <p class="auth-panel-sub">Sign in with your approved Offside Exports member account.</p>

          <form id="auth-signin-form" onsubmit="handleSignInSubmit(event)">
            <div class="form-group" style="margin-bottom: 12px;">
              <label class="form-label">Email Address <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-envelope auth-input-icon"></i>
                <input type="email" id="login-email" class="form-control" placeholder="name@example.com" required autocomplete="email">
              </div>
            </div>

            <div class="form-group" style="margin-bottom: 6px;">
              <label class="form-label">Password <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-lock auth-input-icon"></i>
                <input type="password" id="login-password" class="form-control" placeholder="Enter your password" required autocomplete="current-password">
                <button type="button" class="auth-eye-btn" onclick="togglePasswordVisibility('login-password', this)" aria-label="Show or hide password">
                  <i class="fa-regular fa-eye"></i>
                </button>
              </div>
            </div>

            <div class="auth-row-between">
              <span style="color: var(--text-dim); font-size: 0.74rem;">Min. 8 chars enforced</span>
              <button type="button" class="auth-link-btn" onclick="switchAuthView('forgot')">Forgot Password?</button>
            </div>

            <button type="submit" class="btn btn-primary auth-submit-btn" id="btn-auth-signin">
              <i class="fa-solid fa-right-to-bracket"></i>
              <span>Sign In</span>
            </button>
          </form>

          <div class="auth-divider">or continue with</div>

          <button type="button" class="auth-google-btn" onclick="handleGoogleSignIn()">
            <i class="fa-brands fa-google" style="color: #ea4335;"></i>
            <span>Continue with Google</span>
          </button>

          <div style="text-align: center; margin-top: 14px; font-size: 0.8rem; color: var(--text-muted);">
            New team member? <button type="button" class="auth-link-btn" onclick="switchAuthView('signup')">Create an account</button>
          </div>
        </div>

        <!-- PANEL 2: SIGN UP -->
        <div id="auth-panel-signup" style="display: none;">
          <h2 class="auth-panel-heading">Request Member Access</h2>
          <p class="auth-panel-sub">Create a strong account. Access unlocks after verification &amp; Admin approval.</p>

          <form id="auth-signup-form" onsubmit="handleSignUpSubmit(event)">
            <div class="form-grid" style="gap: 10px; margin-bottom: 10px;">
              <div class="form-group">
                <label class="form-label">Full Name <span class="req">*</span></label>
                <div class="auth-input-wrap">
                  <i class="fa-solid fa-user auth-input-icon"></i>
                  <input type="text" id="signup-name" class="form-control" placeholder="e.g. Ratul Ahmed" required autocomplete="name" style="padding-right: 12px;">
                </div>
              </div>
              <div class="form-group">
                <label class="form-label">Phone / WhatsApp <span class="req">*</span></label>
                <div class="auth-input-wrap">
                  <i class="fa-solid fa-phone auth-input-icon"></i>
                  <input type="tel" id="signup-phone" class="form-control" placeholder="018XXXXXXXX" required autocomplete="tel" style="padding-right: 12px;">
                </div>
              </div>
            </div>

            <div class="form-group" style="margin-bottom: 10px;">
              <label class="form-label">Email Address <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-envelope auth-input-icon"></i>
                <input type="email" id="signup-email" class="form-control" placeholder="member@example.com" required autocomplete="email" style="padding-right: 12px;">
              </div>
            </div>

            <div class="form-group" style="margin-bottom: 4px;">
              <label class="form-label">Strong Password <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-key auth-input-icon"></i>
                <input type="password" id="signup-password" class="form-control" placeholder="Min 8 chars (A-Z, a-z, 0-9, symbol)" required autocomplete="new-password" oninput="evaluateSignupPassword()">
                <button type="button" class="auth-eye-btn" onclick="togglePasswordVisibility('signup-password', this)" aria-label="Show or hide password">
                  <i class="fa-regular fa-eye"></i>
                </button>
              </div>
            </div>

            <div class="pwd-policy-box">
              <div class="pwd-strength-header">
                <span>Password Strength</span>
                <span id="pwd-strength-label">Enter password</span>
              </div>
              <div class="pwd-strength-track">
                <div class="pwd-strength-fill" id="pwd-strength-bar"></div>
              </div>
              <div class="pwd-rules-grid">
                <div class="pwd-rule-item" id="rule-len"><i class="fa-regular fa-circle"></i> 8+ Characters</div>
                <div class="pwd-rule-item" id="rule-upper"><i class="fa-regular fa-circle"></i> Uppercase (A-Z)</div>
                <div class="pwd-rule-item" id="rule-lower"><i class="fa-regular fa-circle"></i> Lowercase (a-z)</div>
                <div class="pwd-rule-item" id="rule-digit"><i class="fa-regular fa-circle"></i> Number (0-9)</div>
                <div class="pwd-rule-item" id="rule-special" style="grid-column: span 2;"><i class="fa-regular fa-circle"></i> Special Character (!@#$%^&amp;*)</div>
              </div>
            </div>

            <div class="form-group" style="margin-bottom: 12px;">
              <label class="form-label">Confirm Password <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-shield-check auth-input-icon"></i>
                <input type="password" id="signup-confirm" class="form-control" placeholder="Re-enter password" required autocomplete="new-password" oninput="evaluateSignupPassword()">
                <button type="button" class="auth-eye-btn" onclick="togglePasswordVisibility('signup-confirm', this)" aria-label="Show or hide password">
                  <i class="fa-regular fa-eye"></i>
                </button>
              </div>
              <div id="pwd-match-hint" style="font-size: 0.72rem; margin-top: 4px; min-height: 15px;"></div>
            </div>

            <button type="submit" class="btn btn-primary auth-submit-btn" id="btn-auth-signup">
              <i class="fa-solid fa-user-plus"></i>
              <span>Create Member Account</span>
            </button>
          </form>

          <div class="auth-divider">or sign up with</div>

          <button type="button" class="auth-google-btn" onclick="handleGoogleSignIn()">
            <i class="fa-brands fa-google" style="color: #ea4335;"></i>
            <span>Continue with Google</span>
          </button>
        </div>

        <!-- PANEL 3: FORGOT PASSWORD -->
        <div id="auth-panel-forgot" style="display: none;">
          <h2 class="auth-panel-heading">Reset Password</h2>
          <p class="auth-panel-sub">Enter your registered email and we will send a password reset link.</p>

          <form id="auth-forgot-form" onsubmit="handleForgotPasswordSubmit(event)">
            <div class="form-group" style="margin-bottom: 16px;">
              <label class="form-label">Registered Email Address <span class="req">*</span></label>
              <div class="auth-input-wrap">
                <i class="fa-solid fa-envelope auth-input-icon"></i>
                <input type="email" id="forgot-email" class="form-control" placeholder="member@example.com" required autocomplete="email" style="padding-right: 12px;">
              </div>
            </div>

            <button type="submit" class="btn btn-primary auth-submit-btn" id="btn-auth-forgot">
              <i class="fa-solid fa-paper-plane"></i>
              <span>Send Reset Link</span>
            </button>
          </form>

          <div style="text-align: center; margin-top: 16px;">
            <button type="button" class="auth-link-btn" onclick="switchAuthView('signin')">
              <i class="fa-solid fa-arrow-left"></i> Back to Sign In
            </button>
          </div>
        </div>

        <!-- PANEL 4: EMAIL VERIFICATION GATE -->
        <div id="auth-panel-verify" style="display: none;">
          <div class="auth-status-card">
            <div class="auth-status-badge-icon verify">
              <i class="fa-solid fa-envelope-circle-check"></i>
            </div>
            <h2 class="auth-panel-heading" style="margin-bottom: 6px;">Verify Your Email</h2>
            <p class="auth-panel-sub" style="margin-bottom: 10px;">
              We sent a verification link to:<br>
              <strong id="verify-email-display" style="color: var(--text-strong);"></strong>
            </p>
            <p style="font-size: 0.76rem; color: var(--text-dim); margin-bottom: 0;">
              Open your inbox or spam folder, click the verification link, then click Continue below.
            </p>
          </div>

          <button type="button" class="btn btn-primary auth-submit-btn" onclick="checkEmailVerificationNow()" style="margin-bottom: 9px;">
            <i class="fa-solid fa-rotate"></i>
            <span>I Verified My Email &mdash; Continue</span>
          </button>

          <button type="button" class="btn btn-outline auth-submit-btn" onclick="resendVerificationEmail()" style="margin-bottom: 9px;">
            <i class="fa-solid fa-paper-plane"></i>
            <span>Resend Verification Email</span>
          </button>

          <button type="button" class="btn btn-outline auth-submit-btn" onclick="handleSignOut()" style="border-color: rgba(239, 68, 68, 0.35); color: var(--accent-red);">
            <i class="fa-solid fa-right-from-bracket"></i>
            <span>Sign Out</span>
          </button>
        </div>

        <!-- PANEL 5: PENDING SUPER ADMIN APPROVAL GATE -->
        <div id="auth-panel-pending" style="display: none;">
          <div class="auth-status-card">
            <div class="auth-status-badge-icon pending">
              <i class="fa-solid fa-user-clock"></i>
            </div>
            <h2 class="auth-panel-heading" style="margin-bottom: 6px;">Pending Admin Approval</h2>
            <p class="auth-panel-sub" style="margin-bottom: 10px;">
              Your email is verified, but access requires Super Admin approval for:<br>
              <strong id="pending-email-display" style="color: var(--text-strong);"></strong>
            </p>
            <div style="font-size: 0.75rem; color: var(--text-dim);">
              Your access request has been queued. Once approved in Team Access, this portal unlocks automatically.
            </div>
          </div>

          <button type="button" class="btn btn-primary auth-submit-btn" onclick="refreshApprovalStatusNow()" style="margin-bottom: 9px;">
            <i class="fa-solid fa-arrows-rotate"></i>
            <span>Check Approval Status</span>
          </button>

          <button type="button" class="btn btn-outline auth-submit-btn" onclick="handleSignOut()" style="border-color: rgba(239, 68, 68, 0.35); color: var(--accent-red);">
            <i class="fa-solid fa-right-from-bracket"></i>
            <span>Sign Out</span>
          </button>
        </div>

      </div>
    </div>
  </section>

  <!-- Protected Application Shell (Remains hidden until Firebase Auth & Approval pass) -->
  <div id="app-protected-shell" style="display: none;">

  <!-- ==========================================================================
       1. TOP BRANDING & PAYMENT CHANNELS HEADER
       ========================================================================== -->
  <header class="header-bar">
    <div class="container header-inner">

      <!-- Brand Logo & Title -->
      <a href="#" class="brand-section">
        <div class="brand-logo-wrap">
          <img src="__LOGO_DATA__" alt="Offside Exports Logo" class="brand-logo-img">
        </div>
        <div class="brand-titles">
          <h1>OFFSIDE EXPORTS</h1>
          <div class="brand-subtitle">
            <span class="estd-badge">ESTD 2026</span>
            <span>Customer Ledger & Accounts</span>
          </div>
        </div>
      </a>

      <!-- User's Requested Payment Numbers Bar (Click to Copy) -->
      <div class="payment-pills-bar">
        <button type="button" class="pay-pill invoice-nav-pill" id="header-btn-invoice" onclick="switchMainTab('invoice')" title="Create & download an Offside Exports customer invoice">
          <i class="fa-solid fa-file-invoice-dollar"></i>
          <span>Invoice Studio</span>
          <span class="copy-chip" id="nav-badge-invoice-count">0</span>
        </button>
      </div>

      <!-- Database Status, Theme Switcher & New Customer Button -->
      <div class="header-actions">
        <div class="db-status-pill" id="db-status-indicator" title="Database Connection Status">
          <span class="status-dot-pulse"></span>
          <span id="db-status-text">SQLite Database Connected</span>
        </div>

        <button type="button" class="privacy-toggle-pill revealed" id="privacy-toggle-btn" onclick="toggleAllAmountsVisibility()" style="display: none;" title="Summary amounts visible" aria-label="Toggle amount privacy">
          <i class="fa-regular fa-eye" id="privacy-toggle-icon"></i>
          <span id="privacy-toggle-label">Visible</span>
        </button>

        <button type="button" class="theme-toggle-btn" id="theme-toggle-btn" onclick="toggleTheme()" title="Switch Light / Dark theme" aria-label="Toggle Light or Dark theme">
          <i class="fa-solid fa-sun" id="theme-toggle-icon"></i>
        </button>

        <button type="button" class="theme-toggle-btn" id="btn-activity-log" onclick="openActivityLogModal()" title="View Edit History & Activity Log" aria-label="View Edit History">
          <i class="fa-solid fa-clock-rotate-left"></i>
        </button>

        <button class="btn btn-primary" onclick="openAddModal()">
          <i class="fa-solid fa-user-plus"></i>
          <span>Add Record</span>
        </button>

        <div class="header-user-chip" id="header-user-chip" style="display: none;">
          <span class="header-user-avatar" id="header-user-avatar">U</span>
          <span class="header-user-name" id="header-user-name">Member</span>
          <span class="header-role-tag" id="header-user-role" style="display: none;">Admin</span>
        </div>

        <button type="button" class="btn-admin-team" id="btn-team-access" onclick="openTeamAccessModal()" style="display: none;" title="Approve or manage member access">
          <i class="fa-solid fa-user-shield"></i>
          <span>Team Access</span>
          <span class="admin-pending-badge" id="admin-pending-badge" style="display: none;">0</span>
        </button>

        <button type="button" class="btn-signout-header" id="btn-sign-out" onclick="handleSignOut()" title="Sign Out & Lock Dashboard">
          <i class="fa-solid fa-right-from-bracket"></i>
          <span>Sign Out</span>
        </button>
      </div>

    </div>
  </header>

  <main class="container">

    <!-- Compact Top Bar: Live BD Time + Business Summary (At a Glance) -->
    <section id="business-summary-widget" style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;padding:9px 14px;margin-bottom:12px;border-radius:12px;background:var(--bg-card);border:1px solid var(--border-subtle);">
      <div id="bd-clock-bar" style="display:flex;align-items:center;gap:8px;font-size:0.8rem;">
        <span style="display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:7px;background:rgba(16,185,129,0.14);color:var(--accent-green);font-size:0.78rem;">
          <i class="fa-regular fa-clock"></i>
        </span>
        <span id="bd-date-display" style="font-weight:600;color:var(--text-main);">Loading...</span>
        <span style="color:var(--text-dim);">•</span>
        <span id="bd-time-display" style="font-family:'Outfit',monospace;font-weight:700;color:var(--accent-green);">--:--:--</span>
      </div>

      <div style="display:flex;align-items:center;flex-wrap:wrap;gap:6px;">
        <span style="font-size:0.72rem;font-weight:700;padding:4px 9px;border-radius:8px;background:rgba(59,130,246,0.1);color:#60a5fa;border:1px solid rgba(59,130,246,0.2);">Sales: <strong id="bs-val-sales" style="color:var(--text-main);">৳ 0</strong></span>
        <span style="font-size:0.72rem;font-weight:700;padding:4px 9px;border-radius:8px;background:rgba(16,185,129,0.1);color:var(--accent-green);border:1px solid rgba(16,185,129,0.2);">Collected: <strong id="bs-val-collected">৳ 0</strong></span>
        <span style="font-size:0.72rem;font-weight:700;padding:4px 9px;border-radius:8px;background:rgba(239,68,68,0.1);color:#f87171;border:1px solid rgba(239,68,68,0.2);">Expense: <strong id="bs-val-expense">৳ 0</strong></span>
        <span style="font-size:0.72rem;font-weight:700;padding:4px 9px;border-radius:8px;background:rgba(168,85,247,0.1);color:#c084fc;border:1px solid rgba(168,85,247,0.2);">Profit: <strong id="bs-val-profit">৳ 0</strong></span>

        <div style="display:inline-flex;background:var(--bg-input);padding:2px;border-radius:8px;border:1px solid var(--border-subtle);gap:2px;margin-left:4px;">
          <button type="button" id="bs-btn-today" onclick="setBusinessSummaryMode('today')" style="padding:3px 9px;border-radius:6px;border:none;font-size:0.72rem;font-weight:700;cursor:pointer;background:var(--accent-green);color:#0f172a;">Today</button>
          <button type="button" id="bs-btn-month" onclick="setBusinessSummaryMode('month')" style="padding:3px 9px;border-radius:6px;border:none;font-size:0.72rem;font-weight:700;cursor:pointer;background:transparent;color:var(--text-muted);">Month</button>
        </div>
      </div>
    </section>

    <!-- ==========================================================================
         MASTER TABS: 1. Customer Ledger  |  2. Cash & bKash Register
         ========================================================================== -->
    <section class="master-nav-section">
      <div class="master-nav-tabs">
        <button class="master-tab-btn active" id="tab-btn-customer" onclick="switchMainTab('customer')">
          <i class="fa-solid fa-users-rectangle"></i>
          <span>Customer Ledger</span>
          <span class="master-tab-badge" id="nav-badge-customer-count">0 Clients</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-profit" onclick="switchMainTab('profit')">
          <i class="fa-solid fa-chart-line"></i>
          <span>Product Profit</span>
          <span class="master-tab-badge green" id="nav-badge-profit-month">Month: ৳ 0</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-cashbook" onclick="switchMainTab('cashbook')">
          <i class="fa-solid fa-wallet"></i>
          <span>Cash, bKash &amp; Nagad</span>
          <span class="master-tab-badge green" id="nav-badge-cash-net">Cash: ৳ 0</span>
          <span class="master-tab-badge pink" id="nav-badge-bkash-net">bKash: ৳ 0</span>
          <span class="master-tab-badge orange" id="nav-badge-nagad-net">Nagad: ৳ 0</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-expense" onclick="switchMainTab('expense')">
          <i class="fa-solid fa-receipt"></i>
          <span>Expense Tracker</span>
          <span class="master-tab-badge red" id="nav-badge-expense-total">Expense: ৳ 0</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-partner" onclick="switchMainTab('partner')">
          <i class="fa-solid fa-handshake"></i>
          <span>4 Partners Friday Fund</span>
          <span class="master-tab-badge purple" id="nav-badge-partner-balance">Fund: ৳ 0</span>
        </button>
      </div>
    </section>

    <!-- ==========================================================================
         VIEW 1: CUSTOMER LEDGER
         ========================================================================== -->
    <div id="view-customer-ledger">
    <!-- ==========================================================================
         2. KPI SUMMARY METRIC CARDS (Matching Google Sheet Top Row)
         ========================================================================== -->
    <section class="summary-section">
      <div class="kpi-grid">

        <!-- Total Bill -->
        <div class="kpi-card bill privacy-kpi" onclick="toggleKpiCardPrivacy(this)" role="button" tabindex="0" onkeydown="handleKpiKey(event, this)" title="Tap to view or hide Total Bill">
          <div class="kpi-header">
            <span class="kpi-title">Total Bill</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-file-invoice-dollar"></i></div>
          </div>
          <div class="kpi-value"><span class="privacy-amount-wrap amount-real-wrap">৳ <span id="kpi-total-bill">0</span> <span class="amount-hide-hint"><i class="fa-regular fa-eye-slash"></i></span></span><span class="amount-mask-pill"><span class="mask-dots">৳ ••••••</span><span class="mask-tap-chip"><i class="fa-regular fa-eye"></i> Tap to view</span></span></div>
          <div class="kpi-meta">
            <i class="fa-solid fa-arrow-trend-up"></i>
            <span>Combined value of all orders</span>
          </div>
        </div>

        <!-- Total Received -->
        <div class="kpi-card received privacy-kpi" onclick="toggleKpiCardPrivacy(this)" role="button" tabindex="0" onkeydown="handleKpiKey(event, this)" title="Tap to view or hide Total Received">
          <div class="kpi-header">
            <span class="kpi-title">Total Received</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-trend-up"></i></div>
          </div>
          <div class="kpi-value"><span class="privacy-amount-wrap amount-real-wrap">৳ <span id="kpi-total-received">0</span> <span class="amount-hide-hint"><i class="fa-regular fa-eye-slash"></i></span></span><span class="amount-mask-pill"><span class="mask-dots">৳ ••••••</span><span class="mask-tap-chip"><i class="fa-regular fa-eye"></i> Tap to view</span></span></div>
          <div class="kpi-meta">
            <span>Collection Rate: <strong id="kpi-collection-rate">0%</strong></span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill" id="kpi-progress-bar" style="width: 0%;"></div>
          </div>
        </div>

        <!-- Total Receivable / Due -->
        <div class="kpi-card due privacy-kpi" onclick="toggleKpiCardPrivacy(this)" role="button" tabindex="0" onkeydown="handleKpiKey(event, this)" title="Tap to view or hide Total Receivable">
          <div class="kpi-header">
            <span class="kpi-title">Total Receivable (Due)</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-hand-holding-dollar"></i></div>
          </div>
          <div class="kpi-value"><span class="privacy-amount-wrap amount-real-wrap">৳ <span id="kpi-total-due">0</span> <span class="amount-hide-hint"><i class="fa-regular fa-eye-slash"></i></span></span><span class="amount-mask-pill"><span class="mask-dots">৳ ••••••</span><span class="mask-tap-chip"><i class="fa-regular fa-eye"></i> Tap to view</span></span></div>
          <div class="kpi-meta">
            <i class="fa-solid fa-triangle-exclamation" style="color: var(--accent-red);"></i>
            <span>Outstanding balance from clients</span>
          </div>
        </div>

        <!-- Customer Summary Breakdown -->
        <div class="kpi-card clients">
          <div class="kpi-header">
            <span class="kpi-title">Customer Summary</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-users"></i></div>
          </div>
          <div class="kpi-value"><span id="kpi-total-clients">0</span> <span style="font-size: 1rem; font-weight: normal; color: var(--text-muted);">Clients</span></div>
          <div class="kpi-meta" style="flex-wrap: wrap; gap: 8px;">
            <span style="color: var(--accent-green);"><i class="fa-solid fa-circle-check"></i> Paid: <strong id="kpi-paid-count">0</strong></span>
            <span style="color: var(--accent-amber);"><i class="fa-solid fa-circle-half-stroke"></i> Partial: <strong id="kpi-partial-count">0</strong></span>
            <span style="color: var(--accent-red);"><i class="fa-solid fa-circle-xmark"></i> Due: <strong id="kpi-due-count">0</strong></span>
          </div>
        </div>

      </div>
    </section>

    <!-- ==========================================================================
         3. SEARCH, FILTERS & ACTION TOOLBAR
         ========================================================================== -->
    <section class="toolbar-section">
      <div class="toolbar-card">

        <!-- Top Row: Search & Export/Backup Buttons -->
        <div class="toolbar-top-row">
          <div class="search-input-wrap">
            <i class="fa-solid fa-magnifying-glass"></i>
            <input type="text" id="table-search-input" class="search-input" placeholder="Search by customer name, invoice no, or phone..." oninput="filterRecords()">
          </div>

          <div class="toolbar-actions">
            <button type="button" class="btn btn-outline btn-sm" id="btn-sf-ledger-refresh" onclick="invBulkRefreshSteadfastStatus()" title="Refresh delivery status for all active Steadfast parcels">
              <i class="fa-solid fa-truck-fast" style="color: #14b8a6;"></i>
              <span>Steadfast Status</span>
            </button>

            <button class="btn btn-outline btn-sm" onclick="exportToExcelCSV()" title="Download Excel / CSV file">
              <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
              <span>Excel (CSV)</span>
            </button>

            <button class="btn btn-outline btn-sm" onclick="printTableReport()" title="Print ledger or save as PDF">
              <i class="fa-solid fa-print"></i>
              <span>Print / PDF</span>
            </button>

            <button class="btn btn-outline btn-sm" onclick="openBackupModal()" title="Database Backup & Restore">
              <i class="fa-solid fa-database" style="color: #38bdf8;"></i>
              <span>Database Backup</span>
            </button>

            <button class="btn btn-success btn-sm" onclick="openAddModal()">
              <i class="fa-solid fa-plus"></i>
              <span>New Customer</span>
            </button>
          </div>
        </div>

        <!-- Bottom Row: Filter Pills (All, Due, Partial, Paid, Payment Methods) -->
        <div class="filter-tabs-row">
          <div class="status-filter-pills">
            <button class="filter-pill active" onclick="setStatusFilter('all', this)">
              <i class="fa-solid fa-list-ul"></i> All Clients <span class="count-tag" id="filter-count-all">0</span>
            </button>
            <button class="filter-pill due-pill" onclick="setStatusFilter('due', this)">
              <i class="fa-solid fa-circle-xmark" style="color: var(--accent-red);"></i> Unpaid / Due <span class="count-tag" id="filter-count-due">0</span>
            </button>
            <button class="filter-pill partial-pill" onclick="setStatusFilter('partial', this)">
              <i class="fa-solid fa-circle-half-stroke" style="color: var(--accent-amber);"></i> Partial Paid <span class="count-tag" id="filter-count-partial">0</span>
            </button>
            <button class="filter-pill paid-pill" onclick="setStatusFilter('paid', this)">
              <i class="fa-solid fa-circle-check" style="color: var(--accent-green);"></i> Fully Paid <span class="count-tag" id="filter-count-paid">0</span>
            </button>
          </div>

          <div class="filter-dropdowns">
            <select id="method-filter-select" class="select-input" onchange="filterRecords()">
              <option value="all">All Payment Methods</option>
              <option value="bKash">bKash</option>
              <option value="Rocket">Rocket</option>
              <option value="Cash">Cash</option>
              <option value="Nagad">Nagad</option>
              <option value="none">Unspecified Method</option>
            </select>

            <select id="sort-select" class="select-input" onchange="filterRecords()">
              <option value="date-desc">Date: Newest First</option>
              <option value="date-asc">Date: Oldest First</option>
              <option value="due-desc">Due Amount: Highest First</option>
              <option value="bill-desc">Total Bill: Highest First</option>
              <option value="name-asc">Name: A - Z</option>
            </select>
          </div>
        </div>

      </div>
    </section>

    <!-- ==========================================================================
         4. THE MASTER LEDGER TABLE (Identical to User's Excel Sheet)
         ========================================================================== -->
    <section class="table-section">
      <div class="table-card">
        <div class="table-header-meta">
          <div class="table-title">
            <i class="fa-solid fa-table-list" style="color: var(--blue-glow);"></i>
            <span>Client Receipts & Receivables Ledger</span>
          </div>
          <div class="table-sub-hint">
            <i class="fa-solid fa-shield-halved" style="color: #10b981;"></i>
            <span>Auto-Save Active: Protected in Firebase Cloud Database</span>
          </div>
        </div>

        <div class="table-responsive">
          <table class="ledger-table" id="main-ledger-table">
            <thead>
              <tr>
                <th style="width: 40px;" class="text-center">#</th>
                <th style="min-width: 105px;">Date</th>
                <th style="min-width: 160px;">Client Name</th>
                <th style="min-width: 100px;">Order / Invoice #</th>
                <th class="text-right" style="min-width: 110px;">Total Bill (BDT)</th>
                <th class="text-right" style="min-width: 110px;">Received (BDT)</th>
                <th class="text-right" style="min-width: 120px;">Receivable (Due)</th>
                <th style="min-width: 110px;">Payment Method</th>
                <th style="min-width: 110px;">Due / Pay Date</th>
                <th class="text-center" style="min-width: 90px;">Status</th>
                <th style="min-width: 140px;">Notes</th>
                <th class="text-right" style="min-width: 140px;">Actions</th>
              </tr>
            </thead>
            <tbody id="ledger-table-body">
              <!-- Rendered via JavaScript -->
            </tbody>
          </table>
        </div>

        <div id="table-empty-placeholder" class="empty-state" style="display: none;">
          <i class="fa-solid fa-folder-open"></i>
          <h3>No Records Found</h3>
          <p>No customer records match your current search or filter criteria.</p>
        </div>

      </div>
    </section>
    </div><!-- End of view-customer-ledger -->

    <!-- ==========================================================================
         VIEW 2: CASH & BKASH REGISTER
         ========================================================================== -->
    <div id="view-cash-register" style="display: none;">

      <!-- 1. Cash, bKash, Nagad & Rocket KPI Summary Cards -->
      <section class="summary-section">
        <!-- Prominent Always-Visible Total Amount Banner -->
        <div id="cashreg-total-banner" style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:14px 18px;margin-bottom:14px;border-radius:16px;background:linear-gradient(135deg,rgba(16,185,129,0.12),rgba(59,130,246,0.10),rgba(249,115,22,0.08));border:1px solid rgba(16,185,129,0.28);">
          <div>
            <div style="font-size:0.74rem;font-weight:700;text-transform:uppercase;letter-spacing:0.6px;color:var(--text-muted);margin-bottom:3px;">
              <i class="fa-solid fa-wallet" style="color:var(--accent-green);margin-right:5px;"></i> Total Available Balance (Cash + bKash + Nagad + Rocket)
            </div>
            <div style="font-family:'Outfit',sans-serif;font-size:1.65rem;font-weight:800;color:var(--text-main);line-height:1.15;">
              ৳ <span id="cashreg-total-net">0</span>
            </div>
            <div id="cashreg-total-formula" style="font-size:0.76rem;color:var(--text-muted);font-weight:600;margin-top:4px;">
              Cash ৳0 + bKash ৳0 + Nagad ৳0 + Rocket ৳0
            </div>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <span style="font-size:0.78rem;font-weight:700;padding:6px 12px;border-radius:10px;background:rgba(16,185,129,0.14);color:var(--accent-green);border:1px solid rgba(16,185,129,0.28);">
              Total In: ৳ <span id="cashreg-total-gross">0</span>
            </span>
            <span style="font-size:0.78rem;font-weight:700;padding:6px 12px;border-radius:10px;background:rgba(239,68,68,0.12);color:var(--accent-red);border:1px solid rgba(239,68,68,0.28);">
              Total Out: ৳ <span id="cashreg-total-exp">0</span>
            </span>
          </div>
        </div>

        <div class="kpi-grid" style="grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));">

          <!-- Cash in Hand KPI -->
          <div class="kpi-card cash-fund" title="Cash in Hand">
            <div class="kpi-header">
              <span class="kpi-title">Cash in Hand</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-wave"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="cash-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-green);"><i class="fa-solid fa-arrow-down"></i> Total Cash In: ৳<strong id="cash-in-total">0</strong></span>
            </div>
            <div id="cash-breakdown-line" style="font-size:0.74rem;color:var(--accent-green);font-weight:700;margin-top:4px;display:none;"></div>
            <div onclick="event.stopPropagation()" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">
              <input type="number" id="inline-add-cash" min="1" step="any" placeholder="+ Add (e.g. 300)" onkeydown="if(event.key==='Enter'){event.preventDefault();inlineAddCashAccount('Cash');}" style="flex:1 1 85px;min-width:0;padding:6px 9px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.8rem;font-weight:600;">
              <button type="button" onclick="inlineAddCashAccount('Cash')" style="flex:0 0 auto;padding:6px 11px;border-radius:8px;border:none;background:var(--accent-green);color:#0f172a;font-weight:800;font-size:0.78rem;cursor:pointer;">+ Add</button>
            </div>
          </div>

          <!-- bKash Balance KPI -->
          <div class="kpi-card bkash-fund" title="bKash Balance">
            <div class="kpi-header">
              <span class="kpi-title">bKash Balance (01834093932)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-mobile-screen-button"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="bkash-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-bkash);"><i class="fa-solid fa-arrow-down"></i> Total bKash In: ৳<strong id="bkash-in-total">0</strong></span>
            </div>
            <div id="bkash-breakdown-line" style="font-size:0.74rem;color:var(--accent-bkash);font-weight:700;margin-top:4px;display:none;"></div>
            <div onclick="event.stopPropagation()" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">
              <input type="number" id="inline-add-bkash" min="1" step="any" placeholder="+ Add (e.g. 300)" onkeydown="if(event.key==='Enter'){event.preventDefault();inlineAddCashAccount('bKash');}" style="flex:1 1 85px;min-width:0;padding:6px 9px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.8rem;font-weight:600;">
              <button type="button" onclick="inlineAddCashAccount('bKash')" style="flex:0 0 auto;padding:6px 11px;border-radius:8px;border:none;background:#e2136e;color:#ffffff;font-weight:800;font-size:0.78rem;cursor:pointer;">+ Add</button>
            </div>
          </div>

          <!-- Nagad Balance KPI -->
          <div class="kpi-card nagad-fund" title="Nagad Balance">
            <div class="kpi-header">
              <span class="kpi-title">Nagad Balance</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-fire-flame-curved"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="nagad-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-nagad);"><i class="fa-solid fa-arrow-down"></i> Total Nagad In: ৳<strong id="nagad-in-total">0</strong></span>
            </div>
            <div id="nagad-breakdown-line" style="font-size:0.74rem;color:var(--accent-nagad);font-weight:700;margin-top:4px;display:none;"></div>
            <div onclick="event.stopPropagation()" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">
              <input type="number" id="inline-add-nagad" min="1" step="any" placeholder="+ Add (e.g. 300)" onkeydown="if(event.key==='Enter'){event.preventDefault();inlineAddCashAccount('Nagad');}" style="flex:1 1 85px;min-width:0;padding:6px 9px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.8rem;font-weight:600;">
              <button type="button" onclick="inlineAddCashAccount('Nagad')" style="flex:0 0 auto;padding:6px 11px;border-radius:8px;border:none;background:linear-gradient(135deg,#ea580c,#f97316);color:#ffffff;font-weight:800;font-size:0.78rem;cursor:pointer;">+ Add</button>
            </div>
          </div>

          <!-- Rocket Balance KPI -->
          <div class="kpi-card rocket-fund" title="Rocket Balance">
            <div class="kpi-header">
              <span class="kpi-title">Rocket Balance (018927170930)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-bolt"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="rocket-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-rocket);"><i class="fa-solid fa-arrow-down"></i> Total Rocket In: ৳<strong id="rocket-in-total">0</strong></span>
            </div>
          </div>

          <!-- Total Combined Vault KPI -->
          <div class="kpi-card total-vault" title="Total Net Funds">
            <div class="kpi-header">
              <span class="kpi-title">Total Net Funds</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-vault"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="grand-net-fund">0</span></div>
            <div class="kpi-meta" style="flex-wrap: wrap; gap: 8px;">
              <span style="color: var(--accent-green);"><i class="fa-solid fa-circle-plus"></i> Total In: ৳<strong id="grand-gross-in">0</strong></span>
              <span style="color: var(--accent-red);"><i class="fa-solid fa-circle-minus"></i> Total Expenses: ৳<strong id="grand-total-exp">0</strong></span>
              <span>• Today Inflow: ৳<strong id="today-cash-collection" style="color: var(--accent-green);">0</strong></span>
            </div>
          </div>

        </div>
      </section>

      <!-- 2. Cash & bKash Action Toolbar -->
      <section class="toolbar-section">
        <div class="toolbar-card">

          <div class="toolbar-top-row">
            <div class="search-input-wrap">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="cash-search-input" class="search-input" placeholder="Search by description, source, or TrxID..." oninput="filterCashbook()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="exportCashbookCSV()" title="Download Cash & bKash Excel / CSV">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="Print Cash Register">
                <i class="fa-solid fa-print"></i>
                <span>Print / PDF</span>
              </button>

              <button class="btn btn-success btn-sm" onclick="openCashModal('Cash', 'in')" title="Record Cash Inflow">
                <i class="fa-solid fa-money-bill-wave"></i>
                <span>+ Cash In</span>
              </button>

              <button class="btn btn-primary btn-sm" onclick="openCashModal('bKash', 'in')" style="background: linear-gradient(135deg, #e2136e, #be0e5b); box-shadow: 0 4px 14px rgba(226, 19, 110, 0.4);" title="Record bKash Inflow">
                <i class="fa-solid fa-mobile-screen-button"></i>
                <span>+ bKash In</span>
              </button>

              <button class="btn btn-primary btn-sm" onclick="openCashModal('Nagad', 'in')" style="background: linear-gradient(135deg, #ea580c, #f97316); box-shadow: 0 4px 14px rgba(234, 88, 12, 0.35);" title="Record Nagad Inflow">
                <i class="fa-solid fa-fire-flame-curved"></i>
                <span>+ Nagad In</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="openCashModal('Total Fund', 'out')" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" title="Record Expense from Total Funds">
                <i class="fa-solid fa-arrow-up-from-bracket"></i>
                <span>- Expense / Draw</span>
              </button>
            </div>
          </div>

          <!-- Cashbook Filters -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setCashFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> All Transactions <span class="count-tag" id="cash-filter-count-all">0</span>
              </button>
              <button class="filter-pill paid-pill" onclick="setCashFilter('in', this)">
                <i class="fa-solid fa-circle-down" style="color: var(--accent-green);"></i> Inflows Only <span class="count-tag" id="cash-filter-count-in">0</span>
              </button>
              <button class="filter-pill due-pill" onclick="setCashFilter('out', this)">
                <i class="fa-solid fa-circle-up" style="color: var(--accent-red);"></i> Expenses Only <span class="count-tag" id="cash-filter-count-out">0</span>
              </button>
              <button class="filter-pill" onclick="setCashFilter('Cash', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-money-bill-wave" style="color: var(--accent-green);"></i> Cash Only <span class="count-tag" id="cash-filter-count-cash">0</span>
              </button>
              <button class="filter-pill" onclick="setCashFilter('bKash', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-mobile-screen" style="color: var(--accent-bkash);"></i> bKash Only <span class="count-tag" id="cash-filter-count-bkash">0</span>
              </button>
              <button class="filter-pill" onclick="setCashFilter('Nagad', this)" style="border-color: rgba(249, 115, 22, 0.4);">
                <i class="fa-solid fa-fire-flame-curved" style="color: var(--accent-nagad);"></i> Nagad Only <span class="count-tag" id="cash-filter-count-nagad">0</span>
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="cash-sort-select" class="select-input" onchange="filterCashbook()">
                <option value="date-desc">Date: Newest First</option>
                <option value="date-asc">Date: Oldest First</option>
                <option value="amount-desc">Amount: Highest First</option>
                <option value="amount-asc">Amount: Lowest First</option>
              </select>
            </div>
          </div>

        </div>
      </section>

      <!-- 3. Cash & bKash Master Transaction Table -->
      <section class="table-section">
        <div class="table-card">
          <div class="table-header-meta" style="flex-wrap:wrap;gap:10px;">
            <div class="table-title">
              <i class="fa-solid fa-cash-register" style="color: var(--blue-glow);"></i>
              <span>Daily Cash & bKash Register</span>
            </div>
            <div style="display:flex;align-items:center;flex-wrap:wrap;gap:6px;">
              <input type="number" id="daily-quick-amt" min="1" step="any" placeholder="Amount (e.g. 500)" onkeydown="if(event.key==='Enter'){event.preventDefault();dailyQuickAdd('bKash');}" style="width:140px;padding:6px 10px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.8rem;font-weight:600;">
              <input type="text" id="daily-quick-source" placeholder="Name / Note (optional)" onkeydown="if(event.key==='Enter'){event.preventDefault();dailyQuickAdd('bKash');}" style="width:150px;padding:6px 10px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.8rem;">
              <button type="button" class="btn btn-success btn-sm" onclick="dailyQuickAdd('Cash', 'in')" style="padding:6px 10px;font-size:0.78rem;">
                <i class="fa-solid fa-plus"></i> Cash
              </button>
              <button type="button" class="btn btn-primary btn-sm" onclick="dailyQuickAdd('bKash', 'in')" style="padding:6px 10px;font-size:0.78rem;background:linear-gradient(135deg,#e2136e,#be0e5b);border:none;">
                <i class="fa-solid fa-plus"></i> bKash
              </button>
              <button type="button" class="btn btn-primary btn-sm" onclick="dailyQuickAdd('Nagad', 'in')" style="padding:6px 10px;font-size:0.78rem;background:linear-gradient(135deg,#ea580c,#f97316);border:none;">
                <i class="fa-solid fa-plus"></i> Nagad
              </button>
              <button type="button" class="btn btn-outline btn-sm" onclick="dailyQuickAdd('Cash', 'out')" style="padding:6px 10px;font-size:0.78rem;border-color:rgba(239,68,68,0.45);color:var(--accent-red);" title="Subtract expense from Cash">
                <i class="fa-solid fa-minus"></i> Cash
              </button>
              <button type="button" class="btn btn-outline btn-sm" onclick="dailyQuickAdd('bKash', 'out')" style="padding:6px 10px;font-size:0.78rem;border-color:rgba(239,68,68,0.45);color:var(--accent-red);" title="Subtract expense from bKash">
                <i class="fa-solid fa-minus"></i> bKash
              </button>
              <button type="button" class="btn btn-outline btn-sm" onclick="dailyQuickAdd('Nagad', 'out')" style="padding:6px 10px;font-size:0.78rem;border-color:rgba(239,68,68,0.45);color:var(--accent-red);" title="Subtract expense from Nagad">
                <i class="fa-solid fa-minus"></i> Nagad
              </button>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="cashbook-ledger-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">Date</th>
                  <th style="width: 130px;">Account</th>
                  <th style="width: 110px;" class="text-center">Type</th>
                  <th>Source / Description</th>
                  <th style="width: 130px;">Reference / TrxID</th>
                  <th style="width: 120px;" class="text-right">Inflow (BDT)</th>
                  <th style="width: 120px;" class="text-right">Outflow (BDT)</th>
                  <th style="width: 90px;" class="text-center">Actions</th>
                </tr>
              </thead>
              <tbody id="cashbook-table-body">
                <!-- Rows injected dynamically via renderCashbookTable() -->
              </tbody>
            </table>
          </div>

          <div id="cashbook-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-wallet"></i>
            <h3>No Cash or bKash Entries Yet</h3>
            <p>Click "+ Cash In" or "+ bKash In" above to record a new transaction.</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-cash-register -->

    <!-- ==========================================================================
         VIEW 3: EXPENSE TRACKER
         ========================================================================== -->
    <div id="view-expense-tracker" style="display: none;">

      <!-- 1. Expense KPI Summary Cards -->
      <section class="summary-section">
        <div class="kpi-grid">

          <!-- Total Expense KPI -->
          <div class="kpi-card exp-total">
            <div class="kpi-header">
              <span class="kpi-title">Total Expenses</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-receipt"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-red);">৳ <span id="exp-total-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-chart-line" style="color: var(--accent-red);"></i>
              <span>Total Entries: <strong id="exp-total-count" style="color: var(--text-strong);">0</strong></span>
            </div>
          </div>

          <!-- This Month Expense KPI -->
          <div class="kpi-card exp-month">
            <div class="kpi-header">
              <span class="kpi-title">This Month Expenses</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-calendar-days"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-amber);">৳ <span id="exp-month-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-regular fa-calendar-check" style="color: var(--accent-amber);"></i>
              <span>All expenses recorded this month</span>
            </div>
          </div>

          <!-- Today Expense KPI -->
          <div class="kpi-card exp-today">
            <div class="kpi-header">
              <span class="kpi-title">Today's Expenses</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-fire"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-rose);">৳ <span id="exp-today-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-clock-rotate-left" style="color: var(--accent-rose);"></i>
              <span>Total spent today</span>
            </div>
          </div>

          <!-- Top Category KPI -->
          <div class="kpi-card exp-top">
            <div class="kpi-header">
              <span class="kpi-title">Top Expense Category</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-chart-pie"></i></div>
            </div>
            <div class="kpi-value" style="font-size: 1.35rem; color: var(--accent-purple); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" id="exp-top-category">None</div>
            <div class="kpi-meta">
              <i class="fa-solid fa-tag" style="color: var(--accent-purple);"></i>
              <span>Spent: ৳ <strong id="exp-top-category-amount" style="color: var(--text-strong);">0</strong></span>
            </div>
          </div>

        </div>
      </section>

      <!-- 2. Expense Action Toolbar -->
      <section class="toolbar-section">
        <div class="toolbar-card">

          <div class="toolbar-top-row">
            <div class="search-input-wrap">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="exp-search-input" class="search-input" placeholder="Search by expense details, category, or voucher..." oninput="filterExpenses()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="exportExpenseCSV()" title="Download Expense CSV">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="Print Expense Ledger">
                <i class="fa-solid fa-print"></i>
                <span>Print / PDF</span>
              </button>

              <button class="btn btn-sm" onclick="openExpenseModal()" style="background: linear-gradient(135deg, #ef4444, #dc2626); color: #ffffff; box-shadow: 0 4px 14px rgba(239, 68, 68, 0.4);" title="Add New Expense">
                <i class="fa-solid fa-plus"></i>
                <span>+ Add Expense</span>
              </button>
            </div>
          </div>

          <!-- Expense Category & Source Filter Tabs -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setExpenseFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> All Expenses <span class="count-tag" id="exp-filter-count-all">0</span>
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Packaging', this)" style="border-color: rgba(59, 130, 246, 0.4);">
                <i class="fa-solid fa-box"></i> Packaging
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Delivery', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-truck-fast"></i> Delivery
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Stock', this)" style="border-color: rgba(245, 158, 11, 0.4);">
                <i class="fa-solid fa-bag-shopping"></i> Stock / Fabric
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Boosting', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-bullhorn"></i> Boosting / Ads
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Cash', this)">
                <i class="fa-solid fa-money-bill-wave" style="color: var(--accent-green);"></i> Paid via Cash
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('bKash', this)">
                <i class="fa-solid fa-mobile-screen" style="color: var(--accent-bkash);"></i> Paid via bKash
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="exp-sort-select" class="select-input" onchange="filterExpenses()">
                <option value="date-desc">Date: Newest First</option>
                <option value="date-asc">Date: Oldest First</option>
                <option value="amount-desc">Amount: Highest First</option>
                <option value="amount-asc">Amount: Lowest First</option>
              </select>
            </div>
          </div>

        </div>
      </section>

      <!-- 3. Expense Ledger Table -->
      <section class="table-section">
        <div class="table-card">
          <div class="table-header-meta">
            <div class="table-title">
              <i class="fa-solid fa-file-invoice-dollar" style="color: var(--accent-red);"></i>
              <span>Offside Exports — Business Expense Ledger</span>
            </div>
            <div class="table-sub-hint">
              <i class="fa-solid fa-shield-check" style="color: #10b981;"></i>
              <span>Cloud Live Sync: All business expenses securely tracked</span>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="expense-ledger-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">Date</th>
                  <th style="width: 170px;">Category</th>
                  <th>Expense Description</th>
                  <th style="width: 130px;">Paid From</th>
                  <th style="width: 130px;">Voucher / Memo</th>
                  <th style="width: 130px;" class="text-right">Amount (BDT)</th>
                  <th style="width: 90px;" class="text-center">Actions</th>
                </tr>
              </thead>
              <tbody id="expense-table-body">
                <!-- Rows injected dynamically via renderExpenseTable() -->
              </tbody>
            </table>
          </div>

          <div id="expense-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-receipt"></i>
            <h3>No Expenses Recorded</h3>
            <p>Click "+ Add Expense" above to log a new business expense.</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-expense-tracker -->

    <!-- ==========================================================================
         VIEW 4: 4 PARTNERS FRIDAY FUND
         ========================================================================== -->
    <div id="view-partner-fund" style="display: none;">

      <!-- 1. Partner Fund KPI Summary Cards -->
      <section class="summary-section">
        <div class="kpi-grid">

          <!-- Total Fund Collected -->
          <div class="kpi-card partner-dep">
            <div class="kpi-header">
              <span class="kpi-title">Total Deposits</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-piggy-bank"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-purple);">৳ <span id="partner-kpi-total-deposit">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-coins" style="color: var(--accent-purple);"></i>
              <span>৳250 weekly Friday contribution per partner</span>
            </div>
          </div>

          <!-- Total Spent from Fund -->
          <div class="kpi-card partner-spent">
            <div class="kpi-header">
              <span class="kpi-title">Total Fund Spent</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-transfer"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-red);">৳ <span id="partner-kpi-total-spent">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-arrow-trend-down" style="color: var(--accent-red);"></i>
              <span>Expenses paid out from partner fund</span>
            </div>
          </div>

          <!-- Available Net Fund Balance -->
          <div class="kpi-card partner-bal">
            <div class="kpi-header">
              <span class="kpi-title">Net Fund Balance</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-vault"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-green);">৳ <span id="partner-kpi-net-balance">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-shield-halved" style="color: var(--accent-green);"></i>
              <span>Total Deposits - Total Spent = Available Fund</span>
            </div>
          </div>

          <!-- Friday Collection Status -->
          <div class="kpi-card partner-status">
            <div class="kpi-header">
              <span class="kpi-title">This Week's Friday Status</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-calendar-check"></i></div>
            </div>
            <div class="kpi-value"><span id="partner-kpi-friday-status">0/4</span> <span style="font-size: 1rem; color: var(--text-muted); font-weight: normal;">Paid</span></div>
            <div class="kpi-meta">
              <i class="fa-regular fa-clock" style="color: var(--accent-blue);"></i>
              <span id="partner-kpi-friday-date">Current Week</span>
            </div>
          </div>

        </div>
      </section>

      <!-- 2. The 4 Partners Individual Member Cards -->
      <section style="margin-bottom: 24px;">
        <div class="partner-grid">

          <!-- 1. Ifty -->
          <div class="partner-member-card">
            <div>
              <div class="partner-member-top">
                <div class="partner-avatar" style="border-color: var(--accent-blue); color: var(--accent-blue);">
                  <i class="fa-solid fa-user-tie"></i>
                </div>
                <div style="flex: 1; min-width: 0;">
                  <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 4px;">
                    <div>
                      <div class="partner-name">Ifty</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-ifty" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="Set or update WhatsApp number">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-ifty">+ Add Number</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-ifty" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>This Friday: ৳250 Due</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-ifty-total">৳ 0</div>
                <div class="partner-stat-sub">Total Contributed | Last Paid: <strong id="partner-stat-ifty-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Ifty')" style="flex: 1; border-color: rgba(59, 130, 246, 0.4); color: var(--accent-blue);">
                <i class="fa-solid fa-plus"></i> ৳250 Deposit
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-ifty" onclick="sendPartnerWhatsAppReminder('Ifty')" title="Send Thursday WhatsApp Reminder">
                <i class="fa-brands fa-whatsapp"></i> Remind
              </button>
            </div>
          </div>

          <!-- 2. Ratul -->
          <div class="partner-member-card">
            <div>
              <div class="partner-member-top">
                <div class="partner-avatar" style="border-color: var(--accent-green); color: var(--accent-green);">
                  <i class="fa-solid fa-user-astronaut"></i>
                </div>
                <div style="flex: 1; min-width: 0;">
                  <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 4px;">
                    <div>
                      <div class="partner-name">Ratul</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-ratul" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="Set or update WhatsApp number">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-ratul">+ Add Number</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-ratul" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>This Friday: ৳250 Due</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-ratul-total">৳ 0</div>
                <div class="partner-stat-sub">Total Contributed | Last Paid: <strong id="partner-stat-ratul-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Ratul')" style="flex: 1; border-color: rgba(16, 185, 129, 0.4); color: var(--accent-green);">
                <i class="fa-solid fa-plus"></i> ৳250 Deposit
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-ratul" onclick="sendPartnerWhatsAppReminder('Ratul')" title="Send Thursday WhatsApp Reminder">
                <i class="fa-brands fa-whatsapp"></i> Remind
              </button>
            </div>
          </div>

          <!-- 3. Hasib -->
          <div class="partner-member-card">
            <div>
              <div class="partner-member-top">
                <div class="partner-avatar" style="border-color: var(--accent-amber); color: var(--accent-amber);">
                  <i class="fa-solid fa-user-ninja"></i>
                </div>
                <div style="flex: 1; min-width: 0;">
                  <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 4px;">
                    <div>
                      <div class="partner-name">Hasib</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-hasib" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="Set or update WhatsApp number">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-hasib">+ Add Number</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-hasib" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>This Friday: ৳250 Due</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-hasib-total">৳ 0</div>
                <div class="partner-stat-sub">Total Contributed | Last Paid: <strong id="partner-stat-hasib-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Hasib')" style="flex: 1; border-color: rgba(245, 158, 11, 0.4); color: var(--accent-amber);">
                <i class="fa-solid fa-plus"></i> ৳250 Deposit
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-hasib" onclick="sendPartnerWhatsAppReminder('Hasib')" title="Send Thursday WhatsApp Reminder">
                <i class="fa-brands fa-whatsapp"></i> Remind
              </button>
            </div>
          </div>

          <!-- 4. Tanjir -->
          <div class="partner-member-card">
            <div>
              <div class="partner-member-top">
                <div class="partner-avatar" style="border-color: var(--accent-bkash); color: var(--accent-bkash);">
                  <i class="fa-solid fa-user-gear"></i>
                </div>
                <div style="flex: 1; min-width: 0;">
                  <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 4px;">
                    <div>
                      <div class="partner-name">Tanjir</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-tanjir" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="Set or update WhatsApp number">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-tanjir">+ Add Number</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-tanjir" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>This Friday: ৳250 Due</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-tanjir-total">৳ 0</div>
                <div class="partner-stat-sub">Total Contributed | Last Paid: <strong id="partner-stat-tanjir-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Tanjir')" style="flex: 1; border-color: rgba(226, 19, 110, 0.4); color: var(--accent-bkash);">
                <i class="fa-solid fa-plus"></i> ৳250 Deposit
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-tanjir" onclick="sendPartnerWhatsAppReminder('Tanjir')" title="Send Thursday WhatsApp Reminder">
                <i class="fa-brands fa-whatsapp"></i> Remind
              </button>
            </div>
          </div>

        </div>
      </section>

      <!-- 3. Partner Fund Toolbar -->
      <section class="toolbar-section">
        <div class="toolbar-card">

          <div class="toolbar-top-row">
            <div class="search-input-wrap">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="partner-search-input" class="search-input" placeholder="Search by partner name, notes, or TrxID..." oninput="filterPartnerFund()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="openPartnerPhonesModal()" title="Configure Partners WhatsApp Numbers">
                <i class="fa-brands fa-whatsapp" style="color: #25D366;"></i>
                <span>WhatsApp Numbers</span>
              </button>

              <button class="btn btn-sm btn-whatsapp-remind" onclick="sendAllDueWhatsAppReminders()" title="Send Thursday WhatsApp reminders to partners with pending Friday dues">
                <i class="fa-solid fa-paper-plane"></i>
                <span>Remind Unpaid</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="exportPartnerFundCSV()" title="Download Partners Fund CSV">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="Print Partners Fund Ledger">
                <i class="fa-solid fa-print"></i>
                <span>Print / PDF</span>
              </button>

              <button class="btn btn-sm" onclick="openPartnerModal('deposit')" style="background: linear-gradient(135deg, #8b5cf6, #7c3aed); color: #ffffff; box-shadow: 0 4px 14px rgba(139, 92, 246, 0.4);" title="Record Friday ৳250 Deposit">
                <i class="fa-solid fa-circle-down"></i>
                <span>+ Friday Deposit</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="openPartnerModal('expense')" style="border-color: rgba(239, 68, 68, 0.5); color: var(--accent-red);" title="Record Partner Fund Expense">
                <i class="fa-solid fa-circle-up"></i>
                <span>- Fund Expense</span>
              </button>
            </div>
          </div>

          <!-- Partner Filter Pills -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setPartnerFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> All Entries <span class="count-tag" id="partner-filter-count-all">0</span>
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Ifty', this)" style="border-color: rgba(59, 130, 246, 0.4);">
                <i class="fa-solid fa-user-tie" style="color: var(--accent-blue);"></i> Ifty
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Ratul', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-user-astronaut" style="color: var(--accent-green);"></i> Ratul
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Hasib', this)" style="border-color: rgba(245, 158, 11, 0.4);">
                <i class="fa-solid fa-user-ninja" style="color: var(--accent-amber);"></i> Hasib
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Tanjir', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-user-gear" style="color: var(--accent-bkash);"></i> Tanjir
              </button>
              <button class="filter-pill paid-pill" onclick="setPartnerFilter('deposit', this)">
                <i class="fa-solid fa-circle-down"></i> Deposits Only
              </button>
              <button class="filter-pill due-pill" onclick="setPartnerFilter('expense', this)">
                <i class="fa-solid fa-circle-up"></i> Expenses Only
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="partner-sort-select" class="select-input" onchange="filterPartnerFund()">
                <option value="date-desc">Date: Newest First</option>
                <option value="date-asc">Date: Oldest First</option>
                <option value="amount-desc">Amount: Highest First</option>
                <option value="amount-asc">Amount: Lowest First</option>
              </select>
            </div>
          </div>

        </div>
      </section>

      <!-- 4. Partner Fund Ledger Table -->
      <section class="table-section">
        <div class="table-card">
          <div class="table-header-meta">
            <div class="table-title">
              <i class="fa-solid fa-handshake-angle" style="color: var(--accent-purple);"></i>
              <span>4 Partners Friday Fund Ledger</span>
            </div>
            <div class="table-sub-hint">
              <i class="fa-solid fa-cloud" style="color: #10b981;"></i>
              <span>Cloud Live Sync: All 4 partners see updates in real time</span>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="partner-fund-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">Date</th>
                  <th style="width: 150px;">Partner / Fund</th>
                  <th style="width: 120px;" class="text-center">Type</th>
                  <th style="width: 130px;">Account</th>
                  <th>Description / Notes</th>
                  <th style="width: 120px;" class="text-right">Inflow (BDT)</th>
                  <th style="width: 120px;" class="text-right">Outflow (BDT)</th>
                  <th style="width: 90px;" class="text-center">Actions</th>
                </tr>
              </thead>
              <tbody id="partner-table-body">
                <!-- Rows injected dynamically via renderPartnerTable() -->
              </tbody>
            </table>
          </div>

          <div id="partner-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-handshake"></i>
            <h3>No Partner Fund Entries Yet</h3>
            <p>Click "+ Friday Deposit" above to log a weekly contribution.</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-partner-fund -->

    <!-- ==========================================================================
         VIEW 5: PRODUCT PROFIT TRACKER (Monthly Resetting)
         ========================================================================== -->
    <div id="view-profit-tracker" style="display: none;">
      <section class="summary-section">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:14px;margin-bottom:18px;padding:16px 20px;border-radius:16px;background:linear-gradient(135deg, rgba(16,185,129,0.12), rgba(56,189,248,0.06));border:1px solid rgba(16,185,129,0.24);">
          <div style="display:flex;align-items:center;gap:12px;">
            <div style="width:42px;height:42px;border-radius:12px;background:rgba(16,185,129,0.18);color:var(--accent-green);display:flex;align-items:center;justify-content:center;font-size:1.15rem;">
              <i class="fa-solid fa-chart-line"></i>
            </div>
            <div>
              <h2 style="margin:0;font-size:1.15rem;color:var(--text-main);font-weight:700;">Product Profit Tracker</h2>
              <p style="margin:2px 0 0;font-size:0.8rem;color:var(--text-muted);">Buying vs Selling profit per item • Auto-resets each new month • Synced &amp; Saved</p>
            </div>
          </div>
          <div style="display:flex;align-items:center;gap:10px;background:var(--bg-card);padding:6px 12px;border-radius:12px;border:1px solid var(--border-subtle);">
            <i class="fa-regular fa-calendar-days" style="color:var(--accent-green);"></i>
            <label for="profit-month-filter" style="font-size:0.8rem;color:var(--text-muted);font-weight:600;">Month:</label>
            <input type="month" id="profit-month-filter" onchange="renderProfitTracker()" style="padding:5px 8px;border-radius:8px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);font-size:0.85rem;font-weight:600;">
          </div>
        </div>

        <div class="kpi-grid">
          <div class="kpi-card bill">
            <div class="kpi-header">
              <span class="kpi-title">Monthly Sales</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-bag-shopping"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="profit-kpi-sales">0</span></div>
            <div class="kpi-sub"><span id="profit-month-label">Current Month</span></div>
          </div>
          <div class="kpi-card due">
            <div class="kpi-header">
              <span class="kpi-title">Buying Cost</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-tags"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="profit-kpi-cost">0</span></div>
            <div class="kpi-sub">Total product cost</div>
          </div>
          <div class="kpi-card received">
            <div class="kpi-header">
              <span class="kpi-title">Net Profit</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-sack-dollar"></i></div>
            </div>
            <div class="kpi-value" id="profit-kpi-net-wrap">৳ <span id="profit-kpi-net">0</span></div>
            <div class="kpi-sub" id="profit-kpi-margin">0% avg margin</div>
          </div>
          <div class="kpi-card rate">
            <div class="kpi-header">
              <span class="kpi-title">Items Sold</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-boxes-stacked"></i></div>
            </div>
            <div class="kpi-value"><span id="profit-kpi-count">0</span></div>
            <div class="kpi-sub">Entries this month</div>
          </div>
        </div>
      </section>

      <section class="table-section" style="margin-bottom:18px;padding:18px;">
        <h3 style="margin:0 0 12px;font-size:0.98rem;color:var(--text-main);"><i class="fa-solid fa-plus-circle" style="color:var(--accent-green);margin-right:6px;"></i>Add Product Sale & Profit</h3>
        <form id="profit-entry-form" onsubmit="handleProfitFormSubmit(event)" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;align-items:end;">
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Product Name *</label>
            <select id="profit-product-name" required onchange="toggleCustomProfitProduct(this.value)" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
              <option value="">Select Product...</option>
              <option value="Jacket">Jacket</option>
              <option value="Hoodie">Hoodie</option>
              <option value="T-Shirt">T-Shirt</option>
              <option value="Underwear">Underwear</option>
              <option value="Polo">Polo</option>
              <option value="Jeans">Jeans</option>
              <option value="Sweatshirt">Sweatshirt</option>
              <option value="Shirt">Shirt</option>
              <option value="Two Quarter">Two Quarter</option>
              <option value="Three Quarter">Three Quarter</option>
              <option value="__custom__">Other (Custom)...</option>
            </select>
            <input type="text" id="profit-product-custom" placeholder="Type product name..." style="display:none;width:100%;margin-top:6px;padding:8px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Quantity</label>
            <input type="number" id="profit-qty" min="1" value="1" oninput="updateProfitLivePreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Buying Price (৳) *</label>
            <input type="number" id="profit-buy-price" min="0" step="any" required placeholder="e.g. 350" oninput="updateProfitLivePreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Selling Price (৳) *</label>
            <input type="number" id="profit-sell-price" min="0" step="any" required placeholder="e.g. 600" oninput="updateProfitLivePreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Date *</label>
            <input type="date" id="profit-date" required style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div style="display:flex;flex-direction:column;gap:4px;">
            <span id="profit-live-preview" style="font-size:0.82rem;font-weight:700;color:var(--accent-green);">Profit: ৳ 0</span>
            <button type="submit" class="btn btn-primary" style="width:100%;justify-content:center;">
              <i class="fa-solid fa-plus"></i> Add Profit
            </button>
          </div>
        </form>
      </section>

      <section class="table-section" style="margin-bottom:18px;border-radius:18px;padding:18px;border:1px solid var(--border-subtle);">
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:16px;padding-bottom:12px;border-bottom:1px solid var(--border-subtle);">
          <div style="display:flex;align-items:center;gap:10px;font-family:'Outfit',sans-serif;font-weight:700;font-size:1.05rem;color:var(--text-main);">
            <span style="width:32px;height:32px;border-radius:10px;background:rgba(16,185,129,0.14);color:var(--accent-green);display:inline-flex;align-items:center;justify-content:center;">
              <i class="fa-solid fa-cubes"></i>
            </span>
            <span>Monthly Product Profit Cards</span>
          </div>
          <span id="profit-table-count-pill" style="font-size:0.78rem;font-weight:700;padding:5px 12px;border-radius:999px;background:rgba(16,185,129,0.14);color:var(--accent-green);letter-spacing:0.3px;">0 items</span>
        </div>
        <div id="profit-cards-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:16px;"></div>
        <div id="profit-empty-state" class="empty-state" style="display:none;padding:36px 20px;text-align:center;">
          <i class="fa-solid fa-chart-line" style="font-size:2rem;color:var(--text-dim);margin-bottom:10px;"></i>
          <p style="margin:0;color:var(--text-muted);">No product profit entries for this month yet.</p>
        </div>
      </section>

      <!-- Monthly Sales, Expense & Profit Visual Chart (Last 6 Months) -->
      <section class="table-section" style="padding:18px;border-radius:16px;border:1px solid var(--border-subtle);">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;margin-bottom:14px;">
          <div style="display:flex;align-items:center;gap:8px;font-family:'Outfit',sans-serif;font-weight:700;font-size:0.98rem;color:var(--text-main);">
            <i class="fa-solid fa-chart-column" style="color:#38bdf8;"></i>
            <span>6-Month Sales, Expense &amp; Profit Chart</span>
          </div>
          <div style="display:flex;align-items:center;gap:12px;font-size:0.74rem;font-weight:600;color:var(--text-muted);">
            <span><span style="display:inline-block;width:10px;height:10px;border-radius:3px;background:#3b82f6;margin-right:4px;"></span>Sales</span>
            <span><span style="display:inline-block;width:10px;height:10px;border-radius:3px;background:#ef4444;margin-right:4px;"></span>Expense</span>
            <span><span style="display:inline-block;width:10px;height:10px;border-radius:3px;background:#10b981;margin-right:4px;"></span>Profit</span>
          </div>
        </div>
        <div id="monthly-profit-chart" style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px;align-items:end;height:185px;padding:14px 8px 6px;border-radius:12px;background:var(--bg-input);border:1px solid var(--border-subtle);"></div>
      </section>
    </div><!-- End of view-profit-tracker -->


    <!-- ==========================================================================
         VIEW 5: OFFSIDE EXPORTS INVOICE STUDIO
         ========================================================================== -->
    <div id="view-invoice-generator" style="display: none;">

      <!-- Studio Top Header & Inner Navigation -->
      <div class="inv-studio-topbar">
        <div class="inv-studio-title">
          <i class="fa-solid fa-file-invoice-dollar"></i>
          <span>OFFSIDE EXPORTS — Order Invoice Studio</span>
        </div>

        <div class="inv-subtabs">
          <button type="button" class="filter-pill active" id="inv-subbtn-builder" onclick="invSwitchSubTab('builder')">
            <i class="fa-solid fa-pen-ruler"></i> Create & Preview Invoice
          </button>
          <button type="button" class="filter-pill" id="inv-subbtn-saved" onclick="invSwitchSubTab('saved')">
            <i class="fa-solid fa-folder-open"></i> Saved Invoices <span class="count-tag" id="inv-saved-tab-count">0</span>
          </button>
          <button type="button" class="btn btn-outline btn-sm" id="btn-steadfast-settings" onclick="openSteadfastSettingsModal()" title="Configure Steadfast Courier Auto-Booking Relay">
            <span class="sf-conn-dot" id="sf-conn-dot"></span>
            <i class="fa-solid fa-truck-fast" style="color: #14b8a6;"></i>
            <span id="sf-topbar-btn-label">Steadfast Settings</span>
          </button>
          <button type="button" class="btn btn-outline btn-sm" onclick="switchMainTab('customer')" title="Return to Customer Ledger">
            <i class="fa-solid fa-arrow-left"></i> Back to Ledger
          </button>
        </div>
      </div>

      <!-- SUB-VIEW A: CREATE INVOICE & LIVE A4 PREVIEW -->
      <div id="inv-subview-builder">
        <div class="inv-builder-grid">

          <!-- LEFT: INVOICE EDITOR -->
          <div>

            <!-- 1. Customer & Invoice Metadata -->
            <div class="inv-editor-card">
              <div class="inv-card-head">
                <h3 class="inv-card-title"><i class="fa-solid fa-user-tag"></i> Customer & Invoice Details</h3>
                <button type="button" class="btn btn-outline btn-sm" onclick="invRegenerateNumber()" title="Generate New Invoice Number">
                  <i class="fa-solid fa-arrows-rotate"></i> New #
                </button>
              </div>

              <div class="inv-form-row">
                <div class="form-group">
                  <label class="form-label">Customer Name <span class="req">*</span></label>
                  <input type="text" id="inv-cust-name" class="form-control" placeholder="e.g. Rahim Ahmed" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">Phone Number <span class="req">*</span></label>
                  <input type="tel" id="inv-cust-phone" class="form-control" placeholder="e.g. 01892717093" oninput="invHandleFieldChange()">
                </div>
              </div>

              <div class="form-group" style="margin-bottom: 12px;">
                <label class="form-label">Delivery Address <span class="req">*</span></label>
                <textarea id="inv-cust-address" class="form-control" rows="2" placeholder="House, Road, Area, District (e.g. House 12, Road 5, Dhanmondi, Dhaka)" oninput="invHandleFieldChange()"></textarea>
              </div>

              <div class="inv-form-row" style="margin-bottom: 0;">
                <div class="form-group">
                  <label class="form-label">Invoice #</label>
                  <input type="text" id="inv-number-input" class="form-control" value="" placeholder="Auto-generated unique #" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">Invoice Date</label>
                  <input type="date" id="inv-date-input" class="form-control" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">Delivery Zone</label>
                  <select id="inv-delivery-zone" class="form-control" onchange="invHandleZoneChange()">
                    <option value="80">Inside Dhaka (৳80)</option>
                    <option value="140">Outside Dhaka (৳140)</option>
                    <option value="120">Sub-Urban / Savar (৳120)</option>
                    <option value="0">Free Delivery (৳0)</option>
                    <option value="custom">Custom Amount</option>
                  </select>
                </div>
              </div>
            </div>

            <!-- 2. Products List -->
            <div class="inv-editor-card">
              <div class="inv-card-head">
                <h3 class="inv-card-title"><i class="fa-solid fa-shirt"></i> Order Items</h3>
                <button type="button" class="btn btn-primary btn-sm" onclick="invAddProductRow()">
                  <i class="fa-solid fa-plus"></i> Add Item
                </button>
              </div>

              <div style="font-size: 0.76rem; color: var(--text-muted);">Quick Add (click to add):</div>
              <div class="inv-quick-chips">
                <span class="inv-quick-chip" onclick="invQuickAddProduct('Oversized Heavyweight Tee', 'L', 1, 750)">+ Oversized Tee (৳750)</span>
                <span class="inv-quick-chip" onclick="invQuickAddProduct('Acid Wash Drop Shoulder', 'XL', 1, 850)">+ Acid Wash (৳850)</span>
                <span class="inv-quick-chip" onclick="invQuickAddProduct('Signature Pique Polo', 'M', 1, 950)">+ Polo Shirt (৳950)</span>
                <span class="inv-quick-chip" onclick="invQuickAddProduct('Heavyweight Fleece Hoodie', 'XL', 1, 1450)">+ Hoodie (৳1,450)</span>
                <span class="inv-quick-chip" onclick="invQuickAddProduct('Relaxed Denim Jeans', '32', 1, 1250)">+ Denim Jeans (৳1,250)</span>
              </div>

              <div style="overflow-x: auto;">
                <table class="inv-products-form-table">
                  <thead>
                    <tr>
                      <th style="min-width: 150px;">Product Name</th>
                      <th style="width: 88px;">Size</th>
                      <th style="width: 68px;">Qty</th>
                      <th style="width: 92px;">Unit ৳</th>
                      <th style="width: 82px;">Total ৳</th>
                      <th style="width: 38px;"></th>
                    </tr>
                  </thead>
                  <tbody id="inv-form-products-body">
                    <!-- Rendered by JS -->
                  </tbody>
                </table>
              </div>
            </div>

            <!-- 3. Payment & Download Actions -->
            <div class="inv-editor-card">
              <div class="inv-card-head">
                <h3 class="inv-card-title"><i class="fa-solid fa-credit-card"></i> Payment & Totals</h3>
                <span style="font-size: 0.75rem; color: var(--gold-primary); font-weight: 700;">All amounts in BDT (৳)</span>
              </div>

              <div class="inv-form-row">
                <div class="form-group">
                  <label class="form-label">Delivery Charge (৳)</label>
                  <input type="number" id="inv-fee-delivery" class="form-control" value="80" min="0" oninput="invHandleCalculations()">
                </div>
                <div class="form-group">
                  <label class="form-label">Discount (৳)</label>
                  <input type="number" id="inv-fee-discount" class="form-control" value="0" min="0" oninput="invHandleCalculations()">
                </div>
                <div class="form-group">
                  <label class="form-label">Amount Paid (৳)</label>
                  <input type="number" id="inv-fee-paid" class="form-control" value="0" min="0" oninput="invHandleCalculations()">
                </div>
              </div>

              <div class="form-group" style="margin-bottom: 12px;">
                <label class="form-label">Payment Method</label>
                <div class="inv-pills-group">
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="Cash on Delivery (COD)" checked onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-truck-ramp-box"></i> Cash on Delivery (COD)</span>
                  </label>
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="bKash (01834093932)" onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-mobile-screen"></i> bKash</span>
                  </label>
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="Rocket (018927170930)" onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-bolt"></i> Rocket</span>
                  </label>
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="Nagad" onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-mobile"></i> Nagad</span>
                  </label>
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="Cash" onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-money-bill-1-wave"></i> Cash</span>
                  </label>
                  <label class="inv-pill-radio">
                    <input type="radio" name="inv-pay-method" value="Bank Transfer" onchange="invHandlePaymentChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-building-columns"></i> Bank</span>
                  </label>
                </div>
              </div>

              <div class="form-group">
                <label class="form-label">Payment Status</label>
                <div class="inv-pills-group">
                  <label class="inv-pill-radio red">
                    <input type="radio" name="inv-pay-status" value="Unpaid" onchange="invHandleStatusChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-circle-xmark"></i> Unpaid</span>
                  </label>
                  <label class="inv-pill-radio gold">
                    <input type="radio" name="inv-pay-status" value="Partially Paid" checked onchange="invHandleStatusChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-clock"></i> Partially Paid</span>
                  </label>
                  <label class="inv-pill-radio green">
                    <input type="radio" name="inv-pay-status" value="Paid" onchange="invHandleStatusChange()">
                    <span class="inv-pill-label"><i class="fa-solid fa-circle-check"></i> Paid</span>
                  </label>
                </div>
              </div>

              <div class="inv-calc-box">
                <div class="inv-calc-line">
                  <span>Items Subtotal:</span>
                  <span id="inv-form-calc-subtotal">৳ 0</span>
                </div>
                <div class="inv-calc-line">
                  <span>Delivery Charge:</span>
                  <span id="inv-form-calc-delivery">+ ৳ 80</span>
                </div>
                <div class="inv-calc-line">
                  <span>Discount:</span>
                  <span id="inv-form-calc-discount" style="color: var(--accent-green);">- ৳ 0</span>
                </div>
                <div class="inv-calc-line total">
                  <span>Total Amount:</span>
                  <span id="inv-form-calc-total" style="color: var(--accent-blue);">৳ 80</span>
                </div>
                <div class="inv-calc-line">
                  <span>Paid Amount:</span>
                  <span id="inv-form-calc-paid" style="color: var(--accent-green);">৳ 0</span>
                </div>
                <div class="inv-calc-line due">
                  <span>Due Amount:</span>
                  <span id="inv-form-calc-due">৳ 80</span>
                </div>
              </div>

              <!-- Steadfast Auto-Dispatch Status & Quick Toggle -->
              <div class="sf-dispatch-strip" id="inv-sf-status-banner">
                <div class="sf-dispatch-left" id="inv-sf-banner-info">
                  <i class="fa-solid fa-truck-fast" style="color: #14b8a6;"></i>
                  <span>Steadfast Courier:</span>
                  <span class="sf-badge unbooked" id="inv-sf-status-chip">Not Booked Yet</span>
                </div>
                <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
                  <label class="sf-auto-label" title="Automatically create a Steadfast parcel when you Save or Download an unbooked invoice">
                    <input type="checkbox" id="inv-sf-quick-auto" onchange="handleQuickAutoSteadfastToggle(this.checked)">
                    <span>Auto-book on Save / Download</span>
                  </label>
                  <button type="button" class="btn btn-outline btn-sm sf-hidden" id="btn-inv-sf-copy-id" style="padding: 4px 9px; font-size: 0.74rem;" onclick="invCopyCurrentSteadfastId()" title="Copy Steadfast Parcel ID to clipboard">
                    <i class="fa-regular fa-copy"></i> Copy ID
                  </button>
                  <button type="button" class="btn btn-whatsapp-remind sf-compact sf-hidden" id="btn-inv-sf-share-wa" onclick="invShareCurrentSteadfastWhatsApp()" title="Share Steadfast Parcel ID &amp; dispatch slip to your WhatsApp group">
                    <i class="fa-brands fa-whatsapp"></i> Send ID to WA
                  </button>
                  <button type="button" class="btn btn-outline btn-sm sf-hidden" id="btn-inv-sf-track" style="padding: 4px 9px; font-size: 0.74rem;" onclick="invRefreshCurrentSteadfastStatus()">
                    <i class="fa-solid fa-arrows-rotate"></i> Track
                  </button>
                </div>
              </div>

              <div class="inv-action-bar">
                <button type="button" class="btn btn-gold" onclick="invSaveCurrent(true)" title="Save invoice to Firebase Cloud Database">
                  <i class="fa-solid fa-floppy-disk"></i> Save Invoice
                </button>
                <button type="button" class="btn btn-steadfast" id="btn-inv-send-steadfast" onclick="invSendCurrentToSteadfast()" title="Add this parcel to Steadfast Courier now">
                  <i class="fa-solid fa-truck-fast"></i> Send to Steadfast
                </button>
                <button type="button" class="btn btn-primary" onclick="invDownloadPDF()" title="Download A4 PDF">
                  <i class="fa-solid fa-file-pdf"></i> Download PDF
                </button>
                <button type="button" class="btn btn-success" onclick="invDownloadPNG()" title="Download High-Res PNG Image">
                  <i class="fa-solid fa-image"></i> Download PNG
                </button>
                <button type="button" class="btn btn-outline" onclick="invPrintDoc()" title="Print A4 Invoice">
                  <i class="fa-solid fa-print"></i> Print
                </button>
                <button type="button" class="btn btn-whatsapp-remind" onclick="invShareWhatsApp()" title="Send invoice summary to customer on WhatsApp">
                  <i class="fa-brands fa-whatsapp"></i> Send WhatsApp
                </button>
                <button type="button" class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" onclick="invResetForm(true)" title="Reset form and start a blank invoice">
                  <i class="fa-solid fa-rotate-left"></i> Reset
                </button>
              </div>
            </div>

          </div>

          <!-- RIGHT: LIVE LUXURY A4 PREVIEW -->
          <div>
            <div class="inv-preview-sticky">
              <div class="inv-preview-controls">
                <div class="inv-preview-controls-title">
                  <i class="fa-solid fa-eye"></i> Live A4 Invoice Preview (Customer Copy)
                </div>
                <div style="display: flex; gap: 6px; flex-wrap: wrap;">
                  <button type="button" class="btn btn-gold btn-sm" onclick="invSaveCurrent(true)"><i class="fa-solid fa-floppy-disk"></i> Save</button>
                  <button type="button" class="btn btn-primary btn-sm" onclick="invDownloadPDF()"><i class="fa-solid fa-file-pdf"></i> PDF</button>
                  <button type="button" class="btn btn-success btn-sm" onclick="invDownloadPNG()"><i class="fa-solid fa-image"></i> PNG</button>
                  <button type="button" class="btn btn-outline btn-sm" onclick="invPrintDoc()"><i class="fa-solid fa-print"></i> Print</button>
                </div>
              </div>

              <div class="inv-preview-wrapper">
                <!-- THE A4 INVOICE DOCUMENT -->
                <div id="inv-preview-container">
                  <div class="inv-top-bar"></div>

                  <!-- 1. Header Section -->
                  <div class="inv-doc-header">
                    <div class="inv-doc-brand-box">
                      <img src="__LOGO_DATA__" alt="OFFSIDE EXPORTS" class="inv-doc-logo">
                      <div class="inv-doc-brand-info">
                        <h2>OFFSIDE EXPORTS</h2>
                        <div class="inv-doc-estd">ESTD 2026 • PREMIUM APPAREL</div>
                        <div class="inv-doc-tagline">“Wear Confidence. Wear Offside.”</div>
                      </div>
                    </div>

                    <div class="inv-doc-meta">
                      <div class="inv-doc-title">ORDER INVOICE</div>
                      <div class="inv-num-pill" id="inv-prev-number">OE-2026-1001</div>
                      <div class="inv-date-text">Date: <span id="inv-prev-date">-</span></div>
                      <div>
                        <span class="inv-status-stamp partial" id="inv-prev-status-stamp">
                          <i class="fa-solid fa-circle"></i> <span id="inv-prev-status-text">PARTIALLY PAID</span>
                        </span>
                      </div>
                    </div>
                  </div>

                  <!-- 2. Customer & Order Meta Grid -->
                  <div class="inv-parties-grid">
                    <div class="inv-party-card">
                      <div class="inv-party-title"><i class="fa-solid fa-user-check"></i> Customer Details</div>
                      <div class="inv-party-name" id="inv-prev-cust-name">Rahim Ahmed</div>
                      <div class="inv-party-row">
                        <i class="fa-solid fa-phone"></i>
                        <span id="inv-prev-cust-phone">01892717093</span>
                      </div>
                      <div class="inv-party-row">
                        <i class="fa-solid fa-location-dot"></i>
                        <span id="inv-prev-cust-address">House 12, Road 5, Dhanmondi, Dhaka</span>
                      </div>
                    </div>

                    <div class="inv-party-card">
                      <div class="inv-party-title"><i class="fa-solid fa-file-lines"></i> Order &amp; Payment Details</div>
                      <div class="inv-party-row">
                        <i class="fa-solid fa-credit-card"></i>
                        <span>Payment Method: <strong id="inv-prev-pay-method">Cash on Delivery (COD)</strong></span>
                      </div>
                      <div class="inv-party-row">
                        <i class="fa-solid fa-truck-fast"></i>
                        <span>Delivery Zone: <strong id="inv-prev-delivery-zone">Inside Dhaka</strong></span>
                      </div>
                      <div class="inv-party-row">
                        <i class="fa-solid fa-shield-halved"></i>
                        <span>Official Authenticated Invoice</span>
                      </div>
                    </div>
                  </div>

                  <!-- 3. Products Table -->
                  <div class="inv-doc-table-wrap">
                    <table class="inv-doc-table">
                      <thead>
                        <tr>
                          <th style="width: 6%;">#</th>
                          <th style="width: 43%;">Item Description</th>
                          <th style="width: 12%;">Size</th>
                          <th style="width: 9%;">Qty</th>
                          <th style="width: 15%;">Unit Price</th>
                          <th style="width: 15%;">Total</th>
                        </tr>
                      </thead>
                      <tbody id="inv-prev-products-body"></tbody>
                    </table>
                  </div>

                  <!-- 4. Totals & Payment Summary Grid -->
                  <div class="inv-totals-grid">
                    <div class="inv-payment-box">
                      <h4><i class="fa-solid fa-wallet"></i> Payment Summary</h4>
                      <div class="inv-pay-row">
                        <span>Payment Method:</span>
                        <strong id="inv-prev-sum-method">Cash on Delivery (COD)</strong>
                      </div>
                      <div class="inv-pay-row">
                        <span>Payment Status:</span>
                        <strong id="inv-prev-sum-status">Partially Paid</strong>
                      </div>
                      <div class="inv-pay-row">
                        <span>Amount Received:</span>
                        <strong id="inv-prev-sum-paid" style="color: #059669;">৳ 0</strong>
                      </div>
                      <div class="inv-pay-row">
                        <span>Remaining Balance:</span>
                        <strong id="inv-prev-sum-due-alt" style="color: #d97706;">৳ 0</strong>
                      </div>
                      <div class="inv-pay-accounts-note">
                        📱 bKash: 01834093932 &nbsp;|&nbsp; 🚀 Rocket: 018927170930
                      </div>
                    </div>

                    <div>
                      <table class="inv-breakdown-table">
                        <tr>
                          <td>Subtotal:</td>
                          <td class="val" id="inv-prev-subtotal">৳ 0</td>
                        </tr>
                        <tr>
                          <td>Delivery Charge:</td>
                          <td class="val" id="inv-prev-delivery">+ ৳ 80</td>
                        </tr>
                        <tr id="inv-prev-discount-row" style="display: none;">
                          <td>Discount:</td>
                          <td class="val" id="inv-prev-discount" style="color: #059669;">- ৳ 0</td>
                        </tr>
                        <tr class="total-row">
                          <td>Total Amount:</td>
                          <td class="val" id="inv-prev-total">৳ 80</td>
                        </tr>
                        <tr>
                          <td>Paid Amount:</td>
                          <td class="val" id="inv-prev-paid" style="color: #059669;">৳ 0</td>
                        </tr>
                        <tr class="due-row">
                          <td>Due Amount:</td>
                          <td class="val" id="inv-prev-due">৳ 80</td>
                        </tr>
                      </table>
                    </div>
                  </div>

                  <!-- 5. Order Confirmation Appreciation Banner -->
                  <div class="inv-appreciation-banner">
                    <div class="inv-appreciation-title">
                      🎉 Your order has been confirmed! Thank you for shopping with OFFSIDE EXPORTS.
                    </div>
                    <div class="inv-appreciation-subtitle">
                      We truly appreciate your trust and support. Your style, our priority!
                    </div>
                  </div>

                  <!-- 6. Footer & Brand Contacts -->
                  <div class="inv-doc-footer">
                    <div class="inv-contact-strip">
                      <a href="https://facebook.com/offsideexports" target="_blank" class="inv-contact-badge fb">
                        <i class="fa-brands fa-facebook"></i> Facebook: Offside Exports
                      </a>
                      <a href="https://wa.me/8801892717093" target="_blank" class="inv-contact-badge wa">
                        <i class="fa-brands fa-whatsapp"></i> WhatsApp: 01892717093
                      </a>
                    </div>
                    <div class="inv-sign-strip">
                      <div>
                        <strong>OFFSIDE EXPORTS</strong> • Wear Confidence. Wear Offside.<br>
                        Dhaka, Bangladesh | Official Verified Clothing Invoice
                      </div>
                      <div class="inv-stamp-box">
                        <div class="inv-sign-line"></div>
                        <span>Authorized Signature</span>
                      </div>
                    </div>
                  </div>

                </div>
                <!-- END #inv-preview-container -->
              </div>
            </div>
          </div>

        </div>
      </div>

      <!-- SUB-VIEW B: SAVED INVOICES DATABASE -->
      <div id="inv-subview-saved" style="display: none;">

        <!-- KPIs -->
        <section class="summary-section" style="padding-top: 0;">
          <div class="kpi-grid">
            <div class="kpi-card bill">
              <div class="kpi-header">
                <span class="kpi-title">Total Saved Invoices</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-file-invoice"></i></div>
              </div>
              <div class="kpi-value"><span id="inv-kpi-count">0</span> <span style="font-size: 1rem; color: var(--text-muted); font-weight: normal;">Invoices</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-cloud" style="color: var(--accent-green);"></i> <span>Stored in Firebase Cloud Database</span></div>
            </div>

            <div class="kpi-card clients">
              <div class="kpi-header">
                <span class="kpi-title">Total Invoiced Value</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-coins"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-total">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-bag-shopping"></i> <span>Combined value of saved invoices</span></div>
            </div>

            <div class="kpi-card received">
              <div class="kpi-header">
                <span class="kpi-title">Total Collected</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-circle-check"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-paid">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-wallet" style="color: var(--accent-green);"></i> <span>Total collected across invoices</span></div>
            </div>

            <div class="kpi-card due">
              <div class="kpi-header">
                <span class="kpi-title">Total Receivable (Due)</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-clock"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-due">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-truck-ramp-box" style="color: var(--accent-red);"></i> <span>Pending COD / balance due</span></div>
            </div>
          </div>
        </section>

        <!-- Saved Invoices Toolbar & Table -->
        <section class="toolbar-section">
          <div class="toolbar-card">
            <div class="toolbar-top-row">
              <div class="search-input-wrap">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="inv-saved-search" class="search-input" placeholder="Search by invoice #, customer name, phone, or address..." oninput="invRenderSavedTable()">
              </div>
              <div class="toolbar-actions">
                <button type="button" class="btn btn-outline btn-sm" id="btn-sf-bulk-refresh" onclick="invBulkRefreshSteadfastStatus()" title="Refresh delivery status for all active Steadfast parcels">
                  <i class="fa-solid fa-arrows-rotate" style="color: var(--accent-green);"></i> <span>Refresh All Status</span>
                </button>
                <button type="button" class="btn btn-outline btn-sm" onclick="invExportSteadfastCSV()" title="Download Steadfast Bulk Upload CSV for unbooked invoices">
                  <i class="fa-solid fa-file-csv" style="color: #14b8a6;"></i> Steadfast CSV
                </button>
                <button type="button" class="btn btn-outline btn-sm" onclick="invExportSavedJSON()">
                  <i class="fa-solid fa-download" style="color: var(--accent-blue);"></i> Backup JSON
                </button>
                <button type="button" class="btn btn-primary btn-sm" onclick="invResetForm(false); invSwitchSubTab('builder');">
                  <i class="fa-solid fa-plus"></i> New Invoice
                </button>
              </div>
            </div>

            <div class="filter-tabs-row">
              <div class="status-filter-pills">
                <button type="button" class="filter-pill active" onclick="invSetSavedFilter('all', this)">All Invoices</button>
                <button type="button" class="filter-pill paid-pill" onclick="invSetSavedFilter('Paid', this)">Paid</button>
                <button type="button" class="filter-pill partial-pill" onclick="invSetSavedFilter('Partially Paid', this)">Partially Paid</button>
                <button type="button" class="filter-pill due-pill" onclick="invSetSavedFilter('Unpaid', this)">Unpaid</button>
              </div>
            </div>
          </div>
        </section>

        <section class="table-section">
          <div class="table-card">
            <div class="table-header-meta">
              <div class="table-title">
                <i class="fa-solid fa-folder-tree" style="color: var(--gold-primary);"></i>
                <span>Offside Exports — Saved Invoices Database</span>
              </div>
              <div class="table-sub-hint">
                <i class="fa-solid fa-cloud" style="color: var(--accent-green);"></i>
                <span>View, edit & export invoices from any authorized device</span>
              </div>
            </div>

            <div class="table-responsive">
              <table class="ledger-table">
                <thead>
                  <tr>
                    <th style="width: 40px;" class="text-center">#</th>
                    <th>Invoice #</th>
                    <th>Date</th>
                    <th>Customer & Phone</th>
                    <th>Items / Zone</th>
                    <th class="text-right">Total Bill</th>
                    <th class="text-right">Paid</th>
                    <th class="text-right">Due</th>
                    <th class="text-center">Status</th>
                    <th class="text-center">Steadfast Courier</th>
                    <th class="text-center">Actions</th>
                  </tr>
                </thead>
                <tbody id="inv-saved-table-body"></tbody>
              </table>
            </div>

            <div id="inv-saved-empty" class="empty-state" style="display: none;">
              <i class="fa-solid fa-file-circle-question"></i>
              <h3>No Saved Invoices Found</h3>
              <p>Create an invoice in the builder and click "Save Invoice".</p>
            </div>
          </div>
        </section>
      </div>

    </div><!-- End of view-invoice-generator -->

  </main>

  <!-- ==========================================================================
       MODAL 1: ADD / EDIT CUSTOMER RECORD
       ========================================================================== -->
  <div class="modal-overlay" id="record-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="record-modal-title">
          <i class="fa-solid fa-user-pen" style="color: var(--blue-glow);"></i>
          <span>Add / Edit Customer Record</span>
        </h3>
        <button class="modal-close-btn" onclick="closeRecordModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="record-form" onsubmit="handleRecordFormSubmit(event)">
          <input type="hidden" id="form-record-id">

          <div class="form-grid">

            <!-- Client Name -->
            <div class="form-group full-width">
              <label class="form-label">Client Name <span class="req">*</span></label>
              <input type="text" id="form-client-name" class="form-control" placeholder="e.g. Mehedy Vai, Jagadeesh, Aziz..." required>
            </div>

            <!-- Phone Number -->
            <div class="form-group">
              <label class="form-label">Phone / WhatsApp Number</label>
              <input type="tel" id="form-phone" class="form-control" placeholder="e.g. 018XXXXXXXX">
            </div>

            <!-- Order / Invoice No -->
            <div class="form-group">
              <label class="form-label">Invoice / Order #</label>
              <input type="text" id="form-invoice-no" class="form-control" placeholder="e.g. INV-027">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">Date <span class="req">*</span></label>
              <input type="date" id="form-date" class="form-control" required>
            </div>

            <!-- Payment Method -->
            <div class="form-group">
              <label class="form-label">Payment Method</label>
              <select id="form-payment-method" class="form-control">
                <option value="">-- Select Method --</option>
                <option value="bKash">bKash (01834093932)</option>
                <option value="Rocket">Rocket (018927170930)</option>
                <option value="Cash">Cash</option>
                <option value="Nagad">Nagad</option>
                <option value="Bank">Bank Transfer</option>
              </select>
            </div>

            <!-- Total Bill -->
            <div class="form-group">
              <label class="form-label">Total Bill (BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="0" id="form-total-bill" class="form-control" placeholder="0" oninput="calculateModalDue()" required>
            </div>

            <!-- Amount Received -->
            <div class="form-group">
              <label class="form-label">Amount Received (BDT)</label>
              <input type="number" step="any" min="0" id="form-amount-received" class="form-control" placeholder="0" oninput="calculateModalDue()">
            </div>

            <!-- Auto Calculation Callout -->
            <div class="calculation-callout">
              <div class="calc-item">
                <span class="calc-label">Total Bill</span>
                <span class="calc-value" id="calc-preview-bill">৳ 0</span>
              </div>
              <div class="calc-item">
                <span class="calc-label">Received</span>
                <span class="calc-value" id="calc-preview-received" style="color: var(--accent-green);">৳ 0</span>
              </div>
              <div class="calc-item">
                <span class="calc-label">Balance Due</span>
                <span class="calc-value due-highlight" id="calc-preview-due">৳ 0</span>
              </div>
            </div>

            <!-- Expected Payment Date -->
            <div class="form-group">
              <label class="form-label">Expected Payment Date</label>
              <input type="date" id="form-expected-date" class="form-control">
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">Notes / Order Details</label>
              <textarea id="form-notes" class="form-control" rows="2" placeholder="Order summary, TrxID, or remarks..."></textarea>
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeRecordModal()">Cancel</button>
            <button type="submit" class="btn btn-success" id="record-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>Save Record</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL 2: QUICK PAY MODAL
       ========================================================================== -->
  <div class="modal-overlay" id="quick-pay-modal">
    <div class="modal-box" style="max-width: 440px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-solid fa-hand-holding-dollar" style="color: var(--accent-green);"></i>
          <span>Receive Payment</span>
        </h3>
        <button class="modal-close-btn" onclick="closeQuickPayModal()">&times;</button>
      </div>

      <div class="modal-body">
        <input type="hidden" id="qp-record-id">

        <div class="quick-pay-card">
          <div class="qp-row">
            <span>Customer:</span>
            <strong id="qp-client-name">-</strong>
          </div>
          <div class="qp-row">
            <span>Total Bill:</span>
            <strong id="qp-total-bill">৳ 0</strong>
          </div>
          <div class="qp-row">
            <span>Previously Paid:</span>
            <strong id="qp-amount-received" style="color: var(--accent-green);">৳ 0</strong>
          </div>
          <div class="qp-row" style="border-top: 1px dashed rgba(255,255,255,0.1); padding-top: 6px; margin-top: 4px;">
            <span>Current Due:</span>
            <strong id="qp-current-due" style="color: var(--accent-red); font-size: 1.05rem;">৳ 0</strong>
          </div>
        </div>

        <form id="quick-pay-form" onsubmit="handleQuickPaySubmit(event)">
          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">Payment Amount (BDT) <span class="req">*</span></label>
            <input type="number" step="any" min="1" id="qp-payment-amount" class="form-control" placeholder="e.g. 500" required style="font-size: 1.1rem; font-weight: 700; color: var(--accent-green);">
          </div>

          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">Payment Method</label>
            <select id="qp-payment-method" class="form-control">
              <option value="bKash">bKash (01834093932)</option>
              <option value="Rocket">Rocket (018927170930)</option>
              <option value="Cash">Cash</option>
              <option value="Nagad">Nagad</option>
              <option value="Bank">Bank Transfer</option>
            </select>
          </div>

          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">Payment Note (TrxID / Date)</label>
            <input type="text" id="qp-notes" class="form-control" placeholder="e.g. TrxID: 9X82...">
          </div>

          <div class="modal-footer" style="padding: 12px 0 0 0; background: transparent;">
            <button type="button" class="btn btn-outline" onclick="closeQuickPayModal()">Cancel</button>
            <button type="submit" class="btn btn-success">
              <i class="fa-solid fa-check"></i>
              <span>Confirm Payment</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL 3: MONEY RECEIPT & INVOICE PRINT VIEW
       ========================================================================== -->
  <div class="modal-overlay" id="edit-profit-modal">
    <div class="modal-box" style="max-width: 440px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-solid fa-pen-to-square" style="color: var(--accent-green);"></i>
          <span>Edit Product Profit</span>
        </h3>
        <button class="modal-close-btn" onclick="closeEditProfitModal()">&times;</button>
      </div>
      <form onsubmit="saveEditedProfitEntry(event)">
        <div class="modal-body" style="display:flex;flex-direction:column;gap:12px;padding:18px;">
          <input type="hidden" id="edit-profit-id">
          <div>
            <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Product Name *</label>
            <input type="text" id="edit-profit-product" required style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
          </div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
            <div>
              <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Quantity *</label>
              <input type="number" id="edit-profit-qty" min="1" required oninput="updateEditProfitPreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
            </div>
            <div>
              <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Date *</label>
              <input type="date" id="edit-profit-date" required style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
            </div>
          </div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
            <div>
              <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Buying Price (per pcs ৳) *</label>
              <input type="number" id="edit-profit-buy" min="0" step="any" required oninput="updateEditProfitPreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
            </div>
            <div>
              <label style="display:block;font-size:0.78rem;color:var(--text-muted);margin-bottom:4px;">Selling Price (per pcs ৳) *</label>
              <input type="number" id="edit-profit-sell" min="0" step="any" required oninput="updateEditProfitPreview()" style="width:100%;padding:9px 12px;border-radius:10px;border:1px solid var(--border-subtle);background:var(--bg-input);color:var(--text-main);">
            </div>
          </div>
          <div id="edit-profit-preview" style="padding:10px 12px;border-radius:10px;background:rgba(16,185,129,0.1);color:var(--accent-green);font-weight:700;font-size:0.86rem;text-align:center;">Profit: ৳ 0</div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-outline btn-sm" onclick="closeEditProfitModal()">Cancel</button>
          <button type="submit" class="btn btn-primary btn-sm"><i class="fa-solid fa-check"></i> Save Changes</button>
        </div>
      </form>
    </div>
  </div>

  <div class="modal-overlay" id="activity-log-modal">
    <div class="modal-box" style="max-width: 600px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-solid fa-clock-rotate-left" style="color: var(--accent-green);"></i>
          <span>Edit History &amp; Activity Log</span>
        </h3>
        <button class="modal-close-btn" onclick="closeActivityLogModal()">&times;</button>
      </div>
      <div class="modal-body" style="max-height: 65vh; overflow-y: auto; padding: 16px;">
        <div id="activity-log-list" style="display: flex; flex-direction: column; gap: 10px;"></div>
        <div id="activity-log-empty" style="display: none; text-align: center; padding: 30px; color: var(--text-muted);">
          <i class="fa-solid fa-clock-rotate-left" style="font-size: 1.8rem; opacity: 0.4; margin-bottom: 8px;"></i>
          <p style="margin: 0;">No edit history recorded yet.</p>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn btn-outline btn-sm" onclick="closeActivityLogModal()">Close</button>
      </div>
    </div>
  </div>

  <div class="modal-overlay" id="receipt-modal">
    <div class="modal-box" style="max-width: 480px; background: #ffffff;">
      <div class="modal-header" style="background: #ffffff; border-bottom: 1px solid #e2e8f0;">
        <h3 class="modal-title" style="color: #0f172a;">
          <i class="fa-solid fa-receipt" style="color: #2563eb;"></i>
          <span>Customer Money Receipt</span>
        </h3>
        <button class="modal-close-btn" style="color: #64748b;" onclick="closeReceiptModal()">&times;</button>
      </div>

      <div class="modal-body" id="printable-receipt-content" style="padding: 18px; background: #f8fafc;">
        <div class="receipt-container" style="background: #ffffff; border-radius: 18px; overflow: hidden; box-shadow: 0 12px 30px -10px rgba(15, 23, 42, 0.16); border: 1px solid #e2e8f0;">
          <!-- Colorful Gradient Brand Header -->
          <div class="receipt-header" style="background: linear-gradient(135deg, #0f172a 0%, #0d9488 55%, #10b981 100%); color: #ffffff; padding: 22px 20px 18px; text-align: center; border-bottom: none; margin-bottom: 0;">
            <div style="display: inline-block; padding: 3px 12px; border-radius: 999px; background: rgba(255,255,255,0.16); font-size: 0.68rem; font-weight: 700; letter-spacing: 1.2px; margin-bottom: 8px;">OFFICIAL MONEY RECEIPT</div>
            <h2 style="margin: 0; font-size: 1.55rem; font-weight: 800; letter-spacing: 0.8px; color: #ffffff;">OFFSIDE EXPORTS</h2>
            <div style="font-size: 0.74rem; color: rgba(255,255,255,0.88); font-weight: 600; margin-top: 3px;">ESTD 2026 • WEAR CONFIDENCE</div>
            <div class="receipt-contacts" style="margin-top: 12px; padding-top: 10px; border-top: 1px dashed rgba(255,255,255,0.28); font-size: 0.73rem; color: rgba(255,255,255,0.95); line-height: 1.55;">
              <div><strong>bKash:</strong> 01834093932 &nbsp;|&nbsp; <strong>Rocket:</strong> 018927170930</div>
              <div><strong>WhatsApp:</strong> 01892717093 &nbsp;|&nbsp; <strong>FB:</strong> Offside Exports</div>
            </div>
          </div>

          <div style="padding: 18px 20px;">
            <!-- Client & Order Info Strip -->
            <div style="display: flex; justify-content: space-between; align-items: center; background: #f1f5f9; padding: 10px 14px; border-radius: 12px; margin-bottom: 14px;">
              <div>
                <div style="font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.6px; color: #64748b; font-weight: 700;">Billed To</div>
                <div id="rcpt-client-name" style="font-size: 1rem; font-weight: 800; color: #0f172a;">-</div>
              </div>
              <div style="text-align: right;">
                <div id="rcpt-inv-no" style="font-size: 0.78rem; font-weight: 700; color: #0d9488;">-</div>
                <div id="rcpt-date" style="font-size: 0.72rem; color: #64748b; margin-top: 2px;">-</div>
              </div>
            </div>

            <!-- Colorful 3-Box Amount Summary -->
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 14px;">
              <div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 12px; padding: 10px 8px; text-align: center;">
                <div style="font-size: 0.66rem; font-weight: 700; color: #2563eb; text-transform: uppercase;">Total Bill</div>
                <div id="rcpt-bill" style="font-size: 0.95rem; font-weight: 800; color: #1e3a8a; margin-top: 3px;">৳ 0</div>
              </div>
              <div style="background: #ecfdf5; border: 1px solid #a7f3d0; border-radius: 12px; padding: 10px 8px; text-align: center;">
                <div style="font-size: 0.66rem; font-weight: 700; color: #059669; text-transform: uppercase;">Received</div>
                <div id="rcpt-received" style="font-size: 0.95rem; font-weight: 800; color: #065f46; margin-top: 3px;">৳ 0</div>
              </div>
              <div style="background: #fff1f2; border: 1px solid #fecdd3; border-radius: 12px; padding: 10px 8px; text-align: center;">
                <div style="font-size: 0.66rem; font-weight: 700; color: #e11d48; text-transform: uppercase;">Balance Due</div>
                <div id="rcpt-due" style="font-size: 0.95rem; font-weight: 800; color: #9f1239; margin-top: 3px;">৳ 0</div>
              </div>
            </div>

            <!-- Payment Method & Notes -->
            <table class="receipt-table" style="width: 100%; border-collapse: collapse; font-size: 0.82rem; color: #334155;">
              <tr>
                <td style="padding: 8px 0; border-bottom: 1px dashed #e2e8f0; color: #64748b;"><strong>Payment Method:</strong></td>
                <td class="text-right" style="padding: 8px 0; border-bottom: 1px dashed #e2e8f0; font-weight: 700; color: #0f172a;" id="rcpt-method">-</td>
              </tr>
              <tr>
                <td style="padding: 8px 0; color: #64748b;"><strong>Notes / Remarks:</strong></td>
                <td class="text-right" style="padding: 8px 0; color: #334155;" id="rcpt-notes">-</td>
              </tr>
            </table>

            <div style="text-align: center; font-size: 0.76rem; color: #0d9488; font-weight: 700; margin-top: 14px; background: #f0fdfa; border: 1px solid #ccfbf1; padding: 9px 12px; border-radius: 10px;">
              Thank you for shopping with Offside Exports!
            </div>
          </div>
        </div>
      </div>

      <div class="modal-footer" style="background: #ffffff; border-top: 1px solid #e2e8f0;">
        <button class="btn btn-outline btn-sm" style="color: #0f172a; border-color: #cbd5e1;" onclick="closeReceiptModal()">Close</button>
        <button class="btn btn-primary btn-sm" id="btn-save-receipt-img" onclick="downloadReceiptAsImage()">
          <i class="fa-solid fa-image"></i>
          <span>Save as Image</span>
        </button>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL 4: DATABASE BACKUP & RESTORE
       ========================================================================== -->
  <div class="modal-overlay" id="backup-modal">
    <div class="modal-box" style="max-width: 520px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-solid fa-database" style="color: var(--blue-glow);"></i>
          <span>Database Backup & Recovery</span>
        </h3>
        <button class="modal-close-btn" onclick="closeBackupModal()">&times;</button>
      </div>

      <div class="modal-body">
        <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 16px;">
          Download a full snapshot of your customer ledger and payment history anytime for extra peace of mind.
        </p>

        <div style="display: flex; flex-direction: column; gap: 12px;">
          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--text-strong);">JSON Backup File</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">Download complete customer ledger JSON in one click</div>
            </div>
            <button class="btn btn-primary btn-sm" onclick="downloadJSONBackup()">
              <i class="fa-solid fa-download"></i> Download JSON
            </button>
          </div>

          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--text-strong);">Excel / CSV Spreadsheet</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">Spreadsheet compatible with Excel & Google Sheets</div>
            </div>
            <button class="btn btn-success btn-sm" onclick="exportToExcelCSV()">
              <i class="fa-solid fa-file-excel"></i> Export CSV
            </button>
          </div>

          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle);">
            <strong style="font-size: 0.9rem; color: var(--text-strong); display: block; margin-bottom: 6px;">Restore from Backup File</strong>
            <div style="font-size: 0.76rem; color: var(--text-muted); margin-bottom: 10px;">Select a previously exported JSON backup file:</div>
            <input type="file" id="restore-file-input" accept=".json" class="form-control" style="padding: 6px;" onchange="handleRestoreFile(event)">
          </div>

          <div style="background: rgba(239, 68, 68, 0.08); padding: 14px; border-radius: var(--radius-md); border: 1px solid rgba(239, 68, 68, 0.25); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--accent-red);">Clear All Customer Records</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">Reset all customer ledger entries to start fresh</div>
            </div>
            <button class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" onclick="clearAllRecords()">
              <i class="fa-solid fa-trash-can"></i> Clear All
            </button>
          </div>
        </div>

      </div>

      <div class="modal-footer">
        <button class="btn btn-outline" onclick="closeBackupModal()">Close</button>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: CASH & BKASH ENTRY
       ========================================================================== -->
  <div class="modal-overlay" id="cash-entry-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="cash-modal-title">
          <i class="fa-solid fa-money-bill-transfer" style="color: var(--blue-glow);"></i>
          <span>Cash & bKash Entry</span>
        </h3>
        <button class="modal-close-btn" onclick="closeCashModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="cash-entry-form" onsubmit="handleCashFormSubmit(event)">
          <input type="hidden" id="cash-form-id">

          <div class="form-grid">

            <!-- Type Switcher (Inflow vs Outflow) -->
            <div class="type-switcher-group">
              <div class="type-option-wrapper">
                <input type="radio" name="cash-type" id="type-in-radio" value="in" class="type-option-input" checked onchange="updateCashModalTheme()">
                <label for="type-in-radio" class="type-option-label type-in">
                  <i class="fa-solid fa-circle-down"></i>
                  <span>Money In (Inflow)</span>
                </label>
              </div>

              <div class="type-option-wrapper">
                <input type="radio" name="cash-type" id="type-out-radio" value="out" class="type-option-input" onchange="updateCashModalTheme()">
                <label for="type-out-radio" class="type-option-label type-out">
                  <i class="fa-solid fa-circle-up"></i>
                  <span>Money Out (Expense)</span>
                </label>
              </div>
            </div>

            <div id="cash-expense-info-banner" style="display: none; grid-column: span 2; background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: var(--radius-sm); padding: 10px 12px; font-size: 0.8rem; color: var(--accent-red);">
              <i class="fa-solid fa-circle-info"></i> This expense deducts directly from <strong>Total Net Funds</strong> without reducing separate Cash or bKash channel totals.
            </div>

            <!-- Payment Account / Channel -->
            <div class="form-group">
              <label class="form-label">Account Channel <span class="req">*</span></label>
              <select id="cash-form-account" class="form-control" required>
                <option value="Cash">Cash</option>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Nagad">🔥 Nagad</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">🏦 Bank Transfer</option>
                <option value="Total Fund">Total Net Funds</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">Amount (BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="cash-form-amount" class="form-control" placeholder="0.00" required style="font-size: 1.1rem; font-weight: 700; color: var(--accent-green);">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">Date <span class="req">*</span></label>
              <input type="date" id="cash-form-date" class="form-control" required>
            </div>

            <!-- Reference / TrxID -->
            <div class="form-group">
              <label class="form-label">Reference / TrxID / Memo</label>
              <input type="text" id="cash-form-ref" class="form-control" placeholder="e.g. TRX92834, MEMO-10">
            </div>

            <!-- Source / Purpose -->
            <div class="form-group full-width">
              <label class="form-label">Source / Purpose <span class="req">*</span></label>
              <input type="text" id="cash-form-source" class="form-control" placeholder="e.g. Daily shop sales, customer payment, courier fee..." required>
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">Additional Notes</label>
              <textarea id="cash-form-notes" class="form-control" rows="2" placeholder="Any extra transaction details..."></textarea>
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeCashModal()">Cancel</button>
            <button type="submit" class="btn btn-success" id="cash-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>Save Entry</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: EXPENSE ENTRY
       ========================================================================== -->
  <div class="modal-overlay" id="expense-entry-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="expense-modal-title">
          <i class="fa-solid fa-receipt" style="color: #f87171;"></i>
          <span>Add Business Expense</span>
        </h3>
        <button class="modal-close-btn" onclick="closeExpenseModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="expense-entry-form" onsubmit="handleExpenseFormSubmit(event)">
          <input type="hidden" id="exp-form-id">

          <div class="form-grid">

            <!-- Category -->
            <div class="form-group full-width">
              <label class="form-label">Expense Category <span class="req">*</span></label>
              <select id="exp-form-category" class="form-control" required>
                <option value="Packaging & Poly Bags">Packaging & Poly Bags</option>
                <option value="Delivery & Courier">Delivery & Courier</option>
                <option value="Stock & Fabric Purchase">Stock & Fabric Purchase</option>
                <option value="Facebook Boosting & Ads">Facebook Boosting & Ads</option>
                <option value="Shop & Office Rent">Shop & Office Rent</option>
                <option value="Electricity & Internet">Electricity & Internet</option>
                <option value="Staff Salary & Wages">Staff Salary & Wages</option>
                <option value="Tea & Refreshments">Tea & Refreshments</option>
                <option value="Tags, Labels & Printing">Tags, Labels & Printing</option>
                <option value="Other Expenses">Other Expenses</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">Expense Amount (BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="exp-form-amount" class="form-control" placeholder="0.00" required style="font-size: 1.15rem; font-weight: 700; color: var(--accent-red);">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">Date <span class="req">*</span></label>
              <input type="date" id="exp-form-date" class="form-control" required>
            </div>

            <!-- Paid From Account -->
            <div class="form-group">
              <label class="form-label">Paid From <span class="req">*</span></label>
              <select id="exp-form-account" class="form-control" required>
                <option value="Total Fund">Total Net Funds</option>
                <option value="Cash">Cash</option>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">Bank / Other</option>
              </select>
            </div>

            <!-- Voucher / Memo No -->
            <div class="form-group">
              <label class="form-label">Voucher / Memo # (Optional)</label>
              <input type="text" id="exp-form-voucher" class="form-control" placeholder="e.g. VOUCH-01, MEMO-99">
            </div>

            <!-- Description -->
            <div class="form-group full-width">
              <label class="form-label">Expense Description <span class="req">*</span></label>
              <input type="text" id="exp-form-desc" class="form-control" placeholder="e.g. 2000 poly bags purchase, RedX courier fee, Meta ad spend..." required>
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">Additional Notes</label>
              <textarea id="exp-form-notes" class="form-control" rows="2" placeholder="Optional notes or TrxID..."></textarea>
            </div>

            <div style="grid-column: span 2; background: rgba(37, 99, 235, 0.08); border: 1px solid rgba(37, 99, 235, 0.25); border-radius: var(--radius-sm); padding: 10px 12px; font-size: 0.78rem; color: var(--text-muted);">
              <i class="fa-solid fa-circle-info" style="color: var(--accent-blue);"></i> This expense automatically deducts from <strong>Total Net Funds</strong> in the Cash & bKash Register while keeping individual Cash and bKash totals unchanged.
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeExpenseModal()">Cancel</button>
            <button type="submit" class="btn" id="exp-save-btn" style="background: linear-gradient(135deg, #ef4444, #dc2626); color: #ffffff;">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>Save Expense</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: PARTNER FUND DEPOSIT & EXPENSE
       ========================================================================== -->
  <div class="modal-overlay" id="partner-fund-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="partner-modal-title">
          <i class="fa-solid fa-handshake" style="color: var(--accent-purple);"></i>
          <span>4 Partners Friday Deposit / Expense</span>
        </h3>
        <button class="modal-close-btn" onclick="closePartnerModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="partner-fund-form" onsubmit="handlePartnerFormSubmit(event)">
          <input type="hidden" id="partner-form-id">

          <div class="form-grid">

            <!-- Type Switcher (Deposit vs Fund Expense) -->
            <div class="type-switcher-group">
              <div class="type-option-wrapper">
                <input type="radio" name="partner-trans-type" id="partner-type-dep" value="deposit" class="type-option-input" checked onchange="updatePartnerModalTheme()">
                <label for="partner-type-dep" class="type-option-label type-in">
                  <i class="fa-solid fa-circle-down"></i>
                  <span>Friday ৳250 Deposit</span>
                </label>
              </div>

              <div class="type-option-wrapper">
                <input type="radio" name="partner-trans-type" id="partner-type-exp" value="expense" class="type-option-input" onchange="updatePartnerModalTheme()">
                <label for="partner-type-exp" class="type-option-label type-out">
                  <i class="fa-solid fa-circle-up"></i>
                  <span>Fund Expense</span>
                </label>
              </div>
            </div>

            <!-- Partner Selection -->
            <div class="form-group" id="partner-select-wrap">
              <label class="form-label">Partner Name <span class="req">*</span></label>
              <select id="partner-form-name" class="form-control" required>
                <option value="Ifty">Ifty</option>
                <option value="Ratul">Ratul</option>
                <option value="Hasib">Hasib</option>
                <option value="Tanjir">Tanjir</option>
                <option value="Shared Fund">Shared Partner Fund</option>
              </select>
            </div>

            <!-- Payment Method -->
            <div class="form-group">
              <label class="form-label">Payment Method <span class="req">*</span></label>
              <select id="partner-form-method" class="form-control" required>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Cash">Cash</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">🏦 Bank Transfer</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">Amount (BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="partner-form-amount" class="form-control" value="250" required style="font-size: 1.15rem; font-weight: 700; color: var(--accent-green);">
            </div>

            <!-- Date (Strictly Friday-Only Dropdown for Deposit, Standard Date for Expense) -->
            <div class="form-group" id="partner-date-group">
              <label class="form-label" id="partner-date-label">Friday Deposit Date <span class="req">*</span></label>
              <select id="partner-form-friday-select" class="form-control" style="font-weight: 600; color: var(--accent-purple); background: var(--bg-input); cursor: pointer;">
                <!-- Populated dynamically with Fridays only! -->
              </select>
              <input type="date" id="partner-form-date" class="form-control" style="display: none;">
            </div>

            <!-- Description / Note -->
            <div class="form-group full-width">
              <label class="form-label">Description / Notes</label>
              <input type="text" id="partner-form-desc" class="form-control" placeholder="e.g. Weekly Friday ৳250 deposit, team snacks...">
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closePartnerModal()">Cancel</button>
            <button type="submit" class="btn btn-success" id="partner-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>Save Entry</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: PARTNER WHATSAPP PHONES SETUP
       ========================================================================== -->
  <div class="modal-overlay" id="partner-phones-modal">
    <div class="modal-box" style="max-width: 480px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-brands fa-whatsapp" style="color: #25D366;"></i>
          <span>Partners WhatsApp Number Setup</span>
        </h3>
        <button class="modal-close-btn" onclick="closePartnerPhonesModal()">&times;</button>
      </div>

      <div class="modal-body">
        <p style="color: var(--text-muted); font-size: 0.86rem; margin-bottom: 16px; line-height: 1.5;">
          Enter each partner's WhatsApp number for automated Thursday reminders and one-click Friday ৳250 deposit alerts:
        </p>

        <form id="partner-phones-form" onsubmit="handleSavePartnerPhones(event)">
          <div class="form-grid" style="grid-template-columns: 1fr; gap: 12px;">

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-tie" style="color: var(--accent-blue);"></i> Ifty WhatsApp Number
              </label>
              <input type="tel" id="input-phone-ifty" class="form-control" placeholder="e.g. 018XXXXXXXX or 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-astronaut" style="color: var(--accent-green);"></i> Ratul WhatsApp Number
              </label>
              <input type="tel" id="input-phone-ratul" class="form-control" placeholder="e.g. 018XXXXXXXX or 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-ninja" style="color: var(--accent-amber);"></i> Hasib WhatsApp Number
              </label>
              <input type="tel" id="input-phone-hasib" class="form-control" placeholder="e.g. 018XXXXXXXX or 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-gear" style="color: var(--accent-bkash);"></i> Tanjir WhatsApp Number
              </label>
              <input type="tel" id="input-phone-tanjir" class="form-control" placeholder="e.g. 018XXXXXXXX or 017XXXXXXXX">
            </div>

          </div>

          <div class="modal-footer" style="margin-top: 20px;">
            <button type="button" class="btn btn-outline" onclick="closePartnerPhonesModal()">Cancel</button>
            <button type="submit" class="btn btn-success" style="background: #25D366; border: none;">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>Save Phone Numbers</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: SUPER ADMIN TEAM ACCESS CONTROL
       ========================================================================== -->
  <div class="modal-overlay" id="team-access-modal">
    <div class="modal-box" style="max-width: 640px;">
      <div class="modal-header">
        <div class="modal-title">
          <i class="fa-solid fa-user-shield" style="color: var(--gold-primary);"></i>
          <span>Team Access &amp; Member Approvals</span>
        </div>
        <button class="modal-close" onclick="closeTeamAccessModal()">&times;</button>
      </div>
      <div class="modal-body" style="max-height: 70vh; overflow-y: auto;">
        <div style="background: rgba(212, 175, 55, 0.1); border: 1px solid rgba(212, 175, 55, 0.3); padding: 10px 14px; border-radius: 10px; font-size: 0.8rem; color: var(--text-muted); margin-bottom: 14px;">
          <i class="fa-solid fa-shield-halved" style="color: var(--gold-primary);"></i>
          Only approved team members can read or edit business data in Firebase Realtime Database.
        </div>

        <div class="team-section-title">
          <span><i class="fa-solid fa-hourglass-half" style="color: var(--accent-amber);"></i> Pending Access Requests</span>
          <span id="team-pending-count-label">0 pending</span>
        </div>
        <div id="admin-pending-list"></div>

        <div class="team-section-title" style="margin-top: 20px;">
          <span><i class="fa-solid fa-users-check" style="color: var(--accent-green);"></i> Approved Team Members</span>
          <span id="team-approved-count-label">1 owner</span>
        </div>
        <div id="admin-approved-list"></div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeTeamAccessModal()">Close</button>
      </div>
    </div>
  </div>


  <!-- ==========================================================================
       MODAL: STEADFAST COURIER SETTINGS & RELAY SETUP
       ========================================================================== -->
  <div class="modal-overlay" id="steadfast-settings-modal">
    <div class="modal-box" style="max-width: 650px;">
      <div class="modal-header">
        <div class="modal-title">
          <i class="fa-solid fa-truck-fast" style="color: #14b8a6;"></i>
          <span>Steadfast Courier Integration &amp; Auto-Booking</span>
        </div>
        <button class="modal-close" onclick="closeSteadfastSettingsModal()">&times;</button>
      </div>
      <div class="modal-body" style="max-height: 74vh; overflow-y: auto;">
        <div id="sf-modal-status-banner" class="sf-dispatch-strip" style="margin-bottom: 14px;">
          <div class="sf-dispatch-left">
            <span class="sf-conn-dot" id="sf-modal-dot"></span>
            <span id="sf-modal-status-text">Not Configured — Connect your secure Google Apps Script Relay below</span>
          </div>
          <span id="sf-modal-balance-pill" class="sf-badge booked" style="display: none;">Balance: ৳ 0</span>
        </div>

        <form id="steadfast-settings-form" onsubmit="handleSaveSteadfastSettings(event)">
          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">Google Apps Script Relay Web App URL <span class="req">*</span></label>
            <input type="url" id="sf-relay-url-input" class="form-control" placeholder="https://script.google.com/macros/s/.../exec">
            <div style="font-size: 0.74rem; color: var(--text-dim); margin-top: 5px;">
              Only Super Admin can change this URL. Steadfast API keys stay hidden safely inside your Google Apps Script account.
            </div>
          </div>

          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 16px;">
            <label class="sf-auto-label" style="background: var(--bg-card); padding: 10px 12px; border-radius: 10px; border: 1px solid var(--border-subtle);">
              <input type="checkbox" id="sf-auto-save-toggle">
              <span>Auto-book on Save Invoice</span>
            </label>
            <label class="sf-auto-label" style="background: var(--bg-card); padding: 10px 12px; border-radius: 10px; border: 1px solid var(--border-subtle);">
              <input type="checkbox" id="sf-auto-download-toggle">
              <span>Auto-book on Download PDF/PNG</span>
            </label>
          </div>

          <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 18px;" id="sf-admin-actions-row">
            <button type="submit" class="btn btn-steadfast" id="btn-sf-save-test">
              <i class="fa-solid fa-plug-circle-check"></i> Save &amp; Test Connection
            </button>
            <button type="button" class="btn btn-outline" id="btn-sf-test-only" onclick="testSteadfastConnection()">
              <i class="fa-solid fa-wifi"></i> Test Existing Relay
            </button>
          </div>
        </form>

        <div style="background: var(--bg-card); border: 1px solid var(--border-subtle); border-radius: 12px; padding: 14px;">
          <div style="display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 8px; flex-wrap: wrap;">
            <strong style="font-size: 0.86rem; color: var(--text-strong);">
              <i class="fa-solid fa-code" style="color: var(--accent-blue);"></i> 1-Minute Secure Setup Guide (Free)
            </strong>
            <button type="button" class="btn btn-outline btn-sm" onclick="copySteadfastRelayScript()">
              <i class="fa-regular fa-copy"></i> Copy Apps Script Code
            </button>
          </div>
          <ol style="margin: 0 0 10px 18px; padding: 0; font-size: 0.77rem; color: var(--text-muted); line-height: 1.55;">
            <li>Open <a href="https://script.google.com" target="_blank" rel="noopener noreferrer" style="color: var(--accent-cyan);">script.google.com</a> &rarr; click <strong>New Project</strong>.</li>
            <li>Click <strong>Copy Apps Script Code</strong> above and paste it into <code>Code.gs</code>.</li>
            <li>Open <a href="https://portal.packzy.com" target="_blank" rel="noopener noreferrer" style="color: var(--accent-cyan);">portal.packzy.com</a> &rarr; <strong>API</strong>, copy your <code>Api-Key</code> &amp; <code>Secret-Key</code>, and paste them into the top two lines of <code>Code.gs</code>.</li>
            <li>Click <strong>Deploy &rarr; New deployment &rarr; Web app</strong> (Execute as: <em>Me</em>, Who has access: <em>Anyone</em>), copy the <code>/exec</code> URL, and paste it above.</li>
          </ol>
          <textarea id="sf-gs-code-box" class="sf-code-box" readonly></textarea>
        </div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeSteadfastSettingsModal()">Close</button>
      </div>
    </div>
  </div>

  <!-- Safe Apps Script Template Store (Zero real keys inside) -->
  <script type="text/plain" id="steadfast-relay-source">__STEADFAST_RELAY_GS__</script>

  </div><!-- End of #app-protected-shell -->

  <!-- Toast Container -->
  <div class="toast-container" id="toast-box"></div>

  <!-- Firebase App, Auth and Realtime Database SDKs (v9 Compat) -->
  <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-app-compat.js"></script>
  <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-auth-compat.js"></script>
  <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-database-compat.js"></script>

  <!-- ==========================================================================
       JAVASCRIPT APPLICATION ENGINE
       Supports SQLite Server API + IndexedDB / LocalStorage Automatic Fallback
       ========================================================================== -->
  <script>
    // Initial 26 records seeded directly from the user's Google Sheet screenshot
    // Initial seed data
    const DEFAULT_SEED_DATA = [];

    // ==========================================================================
    // FIREBASE REALTIME CLOUD DATABASE CONFIGURATION
    // Enables instant live synchronization across all mobile phones & PCs
    // ==========================================================================
    const firebaseConfig = {
      apiKey: "AIzaSyB2JyPThnX0x1exOgXZU0NiZRypvuCLwYU",
      authDomain: "offside-exports.firebaseapp.com",
      databaseURL: "https://offside-exports-default-rtdb.firebaseio.com",
      projectId: "offside-exports",
      storageBucket: "offside-exports.firebasestorage.app",
      messagingSenderId: "958045859769",
      appId: "1:958045859769:web:e46c0383531f4a93cc9068",
      measurementId: "G-C05T8GYVY5"
    };

    const SUPER_ADMIN_EMAIL = "robayet241-35-344@diu.edu.bd";
    let fbAuth = null;
    let rtdb = null;
    let isCloudSynced = false;
    let activeUnlockedUid = null;
    let activeIsSuperAdmin = false;
    let pendingApprovalListenerRef = null;
    let adminRequestsListenerRef = null;
    let adminApprovedListenerRef = null;
    let adminPendingRequests = {};
    let adminApprovedMembers = {};

    try {
      if (typeof firebase !== "undefined") {
        if (!firebase.apps.length) {
          firebase.initializeApp(firebaseConfig);
        }
        if (typeof firebase.auth === "function") {
          fbAuth = firebase.auth();
        }
        rtdb = firebase.database();
      }
    } catch (fbInitErr) {
      console.warn("Firebase init warning:", fbInitErr);
    }

    // State Variables
    let allRecords = [];
    let currentFilterStatus = "all";
    let isServerApiAvailable = false;
    let dbInstance = null;

    // Toast helper
    function showToast(message, type = "success") {
      const box = document.getElementById("toast-box");
      if (!box) return;
      const toast = document.createElement("div");
      const isErr = (type === "error");
      toast.className = `toast ${type}`;
      toast.innerHTML = `
        <i class="fa-solid ${isErr ? "fa-circle-exclamation" : "fa-circle-check"}" style="color: ${isErr ? "#ef4444" : "#10b981"};"></i>
        <span>${message}</span>
      `;
      box.appendChild(toast);
      setTimeout(() => {
        toast.style.transition = "all 0.3s ease";
        toast.style.opacity = "0";
        toast.style.transform = "translateY(10px)";
        setTimeout(() => toast.remove(), 300);
      }, isErr ? 6500 : 3500);
    }

    // Helper: calculate payment status
    function computeStatus(totalBill, amountReceived) {
      const bill = parseFloat(totalBill || 0);
      const rcvd = parseFloat(amountReceived || 0);
      if (rcvd >= bill && bill > 0) return "paid";
      if (rcvd > 0 && rcvd < bill) return "partial";
      return "due";
    }

    // Number formatting helper
    function formatBDT(num) {
      if (isNaN(num) || num === null || num === undefined) return "0";
      return Number(num).toLocaleString("en-IN", { maximumFractionDigits: 2 });
    }

    // ==========================================================================
    // PERSISTENCE ENGINE: FIREBASE REALTIME + LOCALSTORAGE + INDEXEDDB + MYSQL
    // ==========================================================================
    const STORAGE_KEY = "offside_exports_records_v4";
    const INIT_FLAG_KEY = "offside_exports_init_v4";

    // Synchronous LocalStorage save
    function saveToLocalStorage(records) {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(records));
        localStorage.setItem(INIT_FLAG_KEY, "true");
      } catch (err) {
        console.error("LocalStorage write failed:", err);
      }
    }

    function loadFromLocalStorage() {
      try {
        const isInit = localStorage.getItem(INIT_FLAG_KEY);
        if (isInit === "true") {
          const raw = localStorage.getItem(STORAGE_KEY);
          if (raw !== null) {
            return JSON.parse(raw);
          }
        }
      } catch (err) {
        console.error("LocalStorage read failed:", err);
      }
      return null;
    }


    // ==========================================================================
    // CASHBOOK & MASTER TABS STATE & METHODS
    // ==========================================================================
    let currentMainTab = 'customer';
    let allCashRecords = [];
    let currentCashFilter = 'all';
    const CASH_STORAGE_KEY = 'offside_cashbook_records_v1';

    function switchMainTab(tab) {
      currentMainTab = tab;
      const btnCust = document.getElementById('tab-btn-customer');
      const btnCash = document.getElementById('tab-btn-cashbook');
      const btnExp = document.getElementById('tab-btn-expense');
      const btnPartner = document.getElementById('tab-btn-partner');
      const btnProfit = document.getElementById('tab-btn-profit');
      const btnInv = document.getElementById('header-btn-invoice');
      const viewCust = document.getElementById('view-customer-ledger');
      const viewCash = document.getElementById('view-cash-register');
      const viewExp = document.getElementById('view-expense-tracker');
      const viewPartner = document.getElementById('view-partner-fund');
      const viewProfit = document.getElementById('view-profit-tracker');
      const viewInv = document.getElementById('view-invoice-generator');

      btnCust.classList.toggle('active', tab === 'customer');
      btnCash.classList.toggle('active', tab === 'cashbook');
      if (btnExp) btnExp.classList.toggle('active', tab === 'expense');
      if (btnPartner) btnPartner.classList.toggle('active', tab === 'partner');
      if (btnProfit) btnProfit.classList.toggle('active', tab === 'profit');
      if (btnInv) btnInv.classList.toggle('active', tab === 'invoice');

      viewCust.style.display = (tab === 'customer') ? 'block' : 'none';
      viewCash.style.display = (tab === 'cashbook') ? 'block' : 'none';
      if (viewExp) viewExp.style.display = (tab === 'expense') ? 'block' : 'none';
      if (viewPartner) viewPartner.style.display = (tab === 'partner') ? 'block' : 'none';
      if (viewProfit) viewProfit.style.display = (tab === 'profit') ? 'block' : 'none';
      if (viewInv) viewInv.style.display = (tab === 'invoice') ? 'block' : 'none';

      if (tab === 'customer') {
        refreshUI();
      } else if (tab === 'cashbook') {
        updateCashbookUI();
      } else if (tab === 'expense') {
        updateExpenseUI();
      } else if (tab === 'partner') {
        updatePartnerUI();
      } else if (tab === 'profit') {
        initProfitTrackerDefaults();
        renderProfitTracker();
      } else if (tab === 'invoice') {
        invInitForm();
        invRenderSavedTable();
      }
    }

    function saveCashToLocalStorage(records) {
      try {
        localStorage.setItem(CASH_STORAGE_KEY, JSON.stringify(records));
      } catch (err) {
        console.error('Cash LocalStorage write failed:', err);
      }
    }

    function loadCashFromLocalStorage() {
      try {
        const raw = localStorage.getItem(CASH_STORAGE_KEY);
        if (raw !== null) {
          return JSON.parse(raw);
        }
      } catch (err) {
        console.error('Cash LocalStorage read failed:', err);
      }
      return [];
    }

    // Cashbook Realtime Sync Setup (Gated behind verified + approved session)
    function initCashbookRealtime() {
      if (!activeUnlockedUid) return;
      allCashRecords = loadCashFromLocalStorage() || [];
      updateCashbookUI();

      if (rtdb) {
        rtdb.ref('cashbook').on('value', (snapshot) => {
          const val = snapshot.val();
          let list = [];
          if (val) {
            if (Array.isArray(val)) {
              list = val.filter(item => item != null);
            } else if (typeof val === 'object') {
              list = Object.values(val);
            }
            list.sort((a, b) => Number(b.id || 0) - Number(a.id || 0));
          }
          allCashRecords = list;
          saveCashToLocalStorage(allCashRecords);
          updateCashbookUI();
        }, (err) => {
          console.warn('Firebase cashbook sync error:', err);
          handleRealtimePermissionError(err);
        });
      }
    }

    function updateCashbookUI() {
      let cashIn = 0;
      let cashOut = 0;
      let bkashIn = 0;
      let bkashOut = 0;
      let nagadIn = 0;
      let nagadOut = 0;
      let rocketIn = 0;
      let rocketOut = 0;
      let otherIn = 0;
      let cashbookOutTotal = 0;
      let todayIn = 0;

      const todayStr = formatLocalDateISO(new Date());

      allCashRecords.forEach(r => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'in';
        const acc = (r.account || 'Cash').toLowerCase();

        if (type === 'out') {
          cashbookOutTotal += amt;
          if (acc.includes('cash')) cashOut += amt;
          else if (acc.includes('bkash')) bkashOut += amt;
          else if (acc.includes('nagad')) nagadOut += amt;
          else if (acc.includes('rocket')) rocketOut += amt;
          return;
        }

        if (r.date === todayStr) {
          todayIn += amt;
        }

        if (acc.includes('cash')) {
          cashIn += amt;
        } else if (acc.includes('bkash')) {
          bkashIn += amt;
        } else if (acc.includes('nagad')) {
          nagadIn += amt;
        } else if (acc.includes('rocket')) {
          rocketIn += amt;
        } else {
          otherIn += amt;
        }
      });

      // Include all Business Expenses logged in Expense Tracker
      let expenseTrackerTotal = 0;
      if (Array.isArray(allExpenseRecords)) {
        allExpenseRecords.forEach(e => {
          expenseTrackerTotal += parseFloat(e.amount || 0);
        });
      }

      const grossInflow = cashIn + bkashIn + nagadIn + rocketIn + otherIn;
      const combinedExpenses = cashbookOutTotal + expenseTrackerTotal;
      const grandFund = grossInflow - combinedExpenses;

      const cashNet = cashIn - cashOut;
      const bkashNet = bkashIn - bkashOut;
      const nagadNet = nagadIn - nagadOut;
      const rocketNet = rocketIn - rocketOut;

      // Update Prominent Always-Visible Total Amount Banner
      const elRegTotalNet = document.getElementById('cashreg-total-net');
      if (elRegTotalNet) {
        elRegTotalNet.textContent = formatBDT(grandFund);
        elRegTotalNet.parentElement.style.color = (grandFund < 0) ? 'var(--accent-red)' : 'var(--text-main)';
      }
      const elRegTotalGross = document.getElementById('cashreg-total-gross');
      if (elRegTotalGross) elRegTotalGross.textContent = formatBDT(grossInflow);
      const elRegTotalExp = document.getElementById('cashreg-total-exp');
      if (elRegTotalExp) elRegTotalExp.textContent = formatBDT(combinedExpenses);
      const elRegFormula = document.getElementById('cashreg-total-formula');
      if (elRegFormula) {
        const parts = [
          `Cash ৳${formatBDT(cashNet)}`,
          `bKash ৳${formatBDT(bkashNet)}`,
          `Nagad ৳${formatBDT(nagadNet)}`,
          `Rocket ৳${formatBDT(rocketNet)}`
        ];
        if (otherIn > 0) parts.push(`Other ৳${formatBDT(otherIn)}`);
        elRegFormula.textContent = `${parts.join(' + ')}${combinedExpenses > 0 ? `  •  Expenses ৳${formatBDT(combinedExpenses)}` : ''}`;
      }

      // Update Cashbook KPIs (deducts direct Cash/bKash/Nagad/Rocket outflows so remaining balance is exact)
      const elCashNet = document.getElementById('cash-net-total');
      if (elCashNet) elCashNet.textContent = formatBDT(cashNet);
      const elCashIn = document.getElementById('cash-in-total');
      if (elCashIn) elCashIn.textContent = formatBDT(cashIn);

      const elBkashNet = document.getElementById('bkash-net-total');
      if (elBkashNet) elBkashNet.textContent = formatBDT(bkashNet);
      const elBkashIn = document.getElementById('bkash-in-total');
      if (elBkashIn) elBkashIn.textContent = formatBDT(bkashIn);

      const elNagadNet = document.getElementById('nagad-net-total');
      if (elNagadNet) elNagadNet.textContent = formatBDT(nagadNet);
      const elNagadIn = document.getElementById('nagad-in-total');
      if (elNagadIn) elNagadIn.textContent = formatBDT(nagadIn);

      // Update 870 + 300 = 1,170 or 1,170 - 200 = 970 breakdown on Cash, bKash & Nagad cards
      const updateBreakdownEl = (elId, filterFn, totalNet) => {
        const el = document.getElementById(elId);
        if (!el) return;
        const getTs = (r) => (r && r.updated_at ? new Date(r.updated_at).getTime() : 0) || (Number(r && r.id) || 0);
        const txs = allCashRecords
          .filter(r => filterFn((r.account || 'Cash').toLowerCase()) && parseFloat(r.amount || 0) > 0)
          .sort((a, b) => getTs(a) - getTs(b));
        if (txs.length >= 2) {
          const lastTx = txs[txs.length - 1];
          const isOut = (lastTx.type || 'in') === 'out';
          const lastAmt = parseFloat(lastTx.amount || 0);
          const prevAmt = isOut ? (totalNet + lastAmt) : (totalNet - lastAmt);
          if (prevAmt > 0) {
            el.textContent = `${formatBDT(prevAmt)} ${isOut ? '-' : '+'} ${formatBDT(lastAmt)} = ৳ ${formatBDT(totalNet)}`;
            el.style.display = 'block';
            return;
          }
        }
        el.style.display = 'none';
      };
      updateBreakdownEl('cash-breakdown-line', acc => acc.includes('cash'), cashNet);
      updateBreakdownEl('bkash-breakdown-line', acc => acc.includes('bkash'), bkashNet);
      updateBreakdownEl('nagad-breakdown-line', acc => acc.includes('nagad'), nagadNet);

      const elRocketNet = document.getElementById('rocket-net-total');
      if (elRocketNet) elRocketNet.textContent = formatBDT(rocketNet);
      const elRocketIn = document.getElementById('rocket-in-total');
      if (elRocketIn) elRocketIn.textContent = formatBDT(rocketIn);

      const elGrandFund = document.getElementById('grand-net-fund');
      if (elGrandFund) {
        elGrandFund.textContent = formatBDT(grandFund);
        elGrandFund.parentElement.style.color = (grandFund < 0) ? 'var(--accent-red)' : 'var(--text-strong)';
      }
      const elGrandGross = document.getElementById('grand-gross-in');
      if (elGrandGross) elGrandGross.textContent = formatBDT(grossInflow);
      const elGrandExp = document.getElementById('grand-total-exp');
      if (elGrandExp) elGrandExp.textContent = formatBDT(combinedExpenses);
      const elTodayCol = document.getElementById('today-cash-collection');
      if (elTodayCol) elTodayCol.textContent = formatBDT(todayIn);

      // Update Nav Badges (always visible with net balances)
      const elNavCust = document.getElementById('nav-badge-customer-count');
      if (elNavCust) elNavCust.textContent = `${allRecords.length} Clients`;
      setPrivacyNavBadge(document.getElementById('nav-badge-cash-net'), 'Cash', formatBDT(cashNet));
      setPrivacyNavBadge(document.getElementById('nav-badge-bkash-net'), 'bKash', formatBDT(bkashNet));
      setPrivacyNavBadge(document.getElementById('nav-badge-nagad-net'), 'Nagad', formatBDT(nagadNet));

      renderCashbookTable();
    }

    function setCashFilter(filterType, btnElem) {
      currentCashFilter = filterType;
      document.querySelectorAll('#view-cash-register .filter-pill').forEach(b => b.classList.remove('active'));
      if (btnElem) btnElem.classList.add('active');
      renderCashbookTable();
    }

    function filterCashbook() {
      renderCashbookTable();
    }

    function renderCashbookTable() {
      const tbody = document.getElementById('cashbook-table-body');
      const emptyState = document.getElementById('cashbook-empty-placeholder');
      if (!tbody) return;
      tbody.innerHTML = '';

      const query = (document.getElementById('cash-search-input')?.value || '').trim().toLowerCase();
      const sortVal = document.getElementById('cash-sort-select')?.value || 'date-desc';

      let inCount = 0, outCount = 0, cashCount = 0, bkashCount = 0, nagadCount = 0;
      allCashRecords.forEach(r => {
        const type = r.type || 'in';
        const acc = (r.account || 'Cash').toLowerCase();
        if (type === 'in') inCount++; else outCount++;
        if (acc.includes('cash')) cashCount++;
        if (acc.includes('bkash')) bkashCount++;
        if (acc.includes('nagad')) nagadCount++;
      });

      const elCountAll = document.getElementById('cash-filter-count-all');
      if (elCountAll) elCountAll.textContent = allCashRecords.length;
      const elCountIn = document.getElementById('cash-filter-count-in');
      if (elCountIn) elCountIn.textContent = inCount;
      const elCountOut = document.getElementById('cash-filter-count-out');
      if (elCountOut) elCountOut.textContent = outCount;
      const elCountCash = document.getElementById('cash-filter-count-cash');
      if (elCountCash) elCountCash.textContent = cashCount;
      const elCountBkash = document.getElementById('cash-filter-count-bkash');
      if (elCountBkash) elCountBkash.textContent = bkashCount;
      const elCountNagad = document.getElementById('cash-filter-count-nagad');
      if (elCountNagad) elCountNagad.textContent = nagadCount;

      let filtered = allCashRecords.filter(r => {
        const type = r.type || 'in';
        const acc = r.account || 'Cash';

        if (currentCashFilter === 'in' && type !== 'in') return false;
        if (currentCashFilter === 'out' && type !== 'out') return false;
        if (currentCashFilter === 'Cash' && !acc.toLowerCase().includes('cash')) return false;
        if (currentCashFilter === 'bKash' && !acc.toLowerCase().includes('bkash')) return false;
        if (currentCashFilter === 'Nagad' && !acc.toLowerCase().includes('nagad')) return false;

        if (query) {
          const mSource = (r.source || '').toLowerCase().includes(query);
          const mRef = (r.ref || '').toLowerCase().includes(query);
          const mNotes = (r.notes || '').toLowerCase().includes(query);
          const mAcc = (r.account || '').toLowerCase().includes(query);
          if (!mSource && !mRef && !mNotes && !mAcc) return false;
        }
        return true;
      });

      filtered.sort((a, b) => {
        if (sortVal === 'date-desc') return new Date(b.date || 0) - new Date(a.date || 0);
        if (sortVal === 'date-asc') return new Date(a.date || 0) - new Date(b.date || 0);
        if (sortVal === 'amount-desc') return parseFloat(b.amount || 0) - parseFloat(a.amount || 0);
        if (sortVal === 'amount-asc') return parseFloat(a.amount || 0) - parseFloat(b.amount || 0);
        return 0;
      });

      if (filtered.length === 0) {
        if (emptyState) emptyState.style.display = 'block';
        return;
      }
      if (emptyState) emptyState.style.display = 'none';

      filtered.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'in';
        const acc = r.account || 'Cash';
        const accLower = acc.toLowerCase();

        let accBadge = `<span class="account-badge cash"><i class="fa-solid fa-money-bill-wave"></i> ${escapeHtml(acc)}</span>`;
        if (accLower.includes('bkash')) {
          accBadge = `<span class="account-badge bkash"><i class="fa-solid fa-mobile-screen"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('nagad')) {
          accBadge = `<span class="account-badge nagad"><i class="fa-solid fa-fire-flame-curved"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('rocket')) {
          accBadge = `<span class="account-badge rocket"><i class="fa-solid fa-bolt"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('bank')) {
          accBadge = `<span class="account-badge bank"><i class="fa-solid fa-building-columns"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('total') || accLower.includes('fund')) {
          accBadge = `<span class="account-badge bank" style="background: rgba(212, 175, 55, 0.16); color: var(--gold-primary); border-color: rgba(212, 175, 55, 0.35);"><i class="fa-solid fa-vault"></i> ${escapeHtml(acc)}</span>`;
        }

        let typeBadge = type === 'in' 
          ? `<span class="entry-type-badge type-in"><i class="fa-solid fa-circle-down"></i> Inflow</span>` 
          : `<span class="entry-type-badge type-out"><i class="fa-solid fa-circle-up"></i> Outflow</span>`;

        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td class="text-center" style="color: var(--text-dim); font-size: 0.78rem;">${idx + 1}</td>
          <td style="white-space: nowrap; font-size: 0.82rem; color: var(--text-table-head);">
            <i class="fa-regular fa-calendar" style="color: var(--text-dim); margin-right: 4px;"></i>
            ${formatDateDisplay(r.date)}
          </td>
          <td>${accBadge}</td>
          <td class="text-center">${typeBadge}</td>
          <td>
            <div style="font-weight: 600; color: var(--text-main);">${escapeHtml(r.source || '-')}</div>
            ${r.notes ? `<div style="font-size: 0.75rem; color: var(--text-muted);">${escapeHtml(r.notes)}</div>` : ''}
          </td>
          <td style="font-family: 'Outfit', sans-serif; font-size: 0.82rem; color: var(--text-muted);">
            ${r.ref ? escapeHtml(r.ref) : '-'}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-green); font-weight: 700;">
            ${type === 'in' ? `
              <div>৳ ${formatBDT(amt)}</div>
              ${Array.isArray(r.amount_history) && r.amount_history.length > 1 ? `<div style="display:flex;flex-wrap:wrap;justify-content:flex-end;align-items:center;gap:3px;font-size:0.68rem;color:var(--text-muted);font-weight:500;margin-top:2px;">${r.amount_history.map((v, i) => {
                const num = parseFloat(v || 0);
                const isNeg = num < 0;
                const sep = i === 0 ? '' : (isNeg ? '<span>-</span>' : '<span>+</span>');
                const chipBg = isNeg ? 'rgba(239,68,68,0.12)' : 'rgba(16,185,129,0.1)';
                const chipBorder = isNeg ? 'rgba(239,68,68,0.35)' : 'rgba(16,185,129,0.28)';
                const chipColor = isNeg ? 'var(--accent-red, #ef4444)' : 'var(--accent-green)';
                return `${sep}<button type="button" onclick="editCashHistoryItem(${r.id}, ${i})" title="Click to edit" style="background:${chipBg};border:1px solid ${chipBorder};color:${chipColor};border-radius:5px;padding:1px 5px;font-size:0.66rem;cursor:pointer;">${formatBDT(Math.abs(num))}</button>`;
              }).join('')}<span>= ${formatBDT(amt)}</span></div>` : ''}
            ` : '-'}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-red); font-weight: 700;">
            ${type === 'out' ? `৳ ${formatBDT(amt)}` : '-'}
          </td>
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              ${type === 'in' ? `<button class="action-btn pay" onclick="addMoreToCashEntry(${r.id})" title="Add more amount (e.g. +300)"><i class="fa-solid fa-plus"></i></button><button class="action-btn del" onclick="subtractFromCashEntry(${r.id})" title="Subtract expense (e.g. -200)"><i class="fa-solid fa-minus"></i></button>` : ''}
              <button class="action-btn" onclick="openCashEditModal(${r.id})" title="Edit">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteCashRecord(${r.id})" title="Delete">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function openCashModal(defaultAccount = 'Cash', defaultType = 'in') {
      document.getElementById('cash-entry-form').reset();
      document.getElementById('cash-form-id').value = '';
      document.getElementById('cash-modal-title').innerHTML = `
        <i class="fa-solid fa-money-bill-transfer" style="color: var(--blue-glow);"></i>
        <span>Cash & bKash Entry</span>
      `;

      // Select default account
      document.getElementById('cash-form-account').value = defaultAccount;

      // Select default type
      if (defaultType === 'out') {
        document.getElementById('type-out-radio').checked = true;
      } else {
        document.getElementById('type-in-radio').checked = true;
      }

      // Default date to today
      document.getElementById('cash-form-date').value = formatLocalDateISO(new Date());

      updateCashModalTheme();
      document.getElementById('cash-entry-modal').classList.add('active');
    }

    function closeCashModal() {
      document.getElementById('cash-entry-modal').classList.remove('active');
    }

    function updateCashModalTheme() {
      const isOut = document.getElementById('type-out-radio').checked;
      const saveBtn = document.getElementById('cash-save-btn');
      const amtInput = document.getElementById('cash-form-amount');
      const infoBanner = document.getElementById('cash-expense-info-banner');

      if (infoBanner) {
        infoBanner.style.display = isOut ? 'block' : 'none';
      }

      if (isOut) {
        saveBtn.className = 'btn btn-outline';
        saveBtn.style.borderColor = 'rgba(239, 68, 68, 0.6)';
        saveBtn.style.color = 'var(--accent-red)';
        saveBtn.innerHTML = '<i class="fa-solid fa-arrow-up-from-bracket"></i> <span>Save Outflow Entry</span>';
        amtInput.style.color = 'var(--accent-red)';
      } else {
        saveBtn.className = 'btn btn-success';
        saveBtn.style.borderColor = '';
        saveBtn.style.color = '#ffffff';
        saveBtn.innerHTML = '<i class="fa-solid fa-floppy-disk"></i> <span>Save Inflow Entry</span>';
        amtInput.style.color = 'var(--accent-green)';
      }
    }

    function openCashEditModal(id) {
      const rec = allCashRecords.find(r => Number(r.id) === Number(id));
      if (!rec) return;

      document.getElementById('cash-form-id').value = rec.id;
      document.getElementById('cash-form-account').value = rec.account || 'Cash';
      document.getElementById('cash-form-amount').value = rec.amount || 0;
      document.getElementById('cash-form-date').value = rec.date || formatLocalDateISO(new Date());
      document.getElementById('cash-form-source').value = rec.source || '';
      document.getElementById('cash-form-ref').value = rec.ref || '';
      document.getElementById('cash-form-notes').value = rec.notes || '';

      if (rec.type === 'out') {
        document.getElementById('type-out-radio').checked = true;
      } else {
        document.getElementById('type-in-radio').checked = true;
      }

      document.getElementById('cash-modal-title').innerHTML = `
        <i class="fa-solid fa-pen-to-square" style="color: var(--blue-glow);"></i>
        <span>Edit Cash / bKash Entry</span>
      `;

      updateCashModalTheme();
      document.getElementById('cash-entry-modal').classList.add('active');
    }

    async function handleCashFormSubmit(e) {
      e.preventDefault();
      const idVal = document.getElementById('cash-form-id').value;
      const isOut = document.getElementById('type-out-radio').checked;
      const type = isOut ? 'out' : 'in';
      const account = document.getElementById('cash-form-account').value;
      const amount = parseFloat(document.getElementById('cash-form-amount').value || 0);
      const date = document.getElementById('cash-form-date').value;
      const source = document.getElementById('cash-form-source').value.trim();
      const ref = document.getElementById('cash-form-ref').value.trim();
      const notes = document.getElementById('cash-form-notes').value.trim();

      const recordObj = {
        id: idVal ? Number(idVal) : Date.now(),
        type,
        account,
        amount,
        date,
        source,
        ref,
        notes,
        updated_at: new Date().toISOString()
      };

      await saveCashRecord(recordObj);
      closeCashModal();
    }

    async function dailyQuickAdd(account, txType = 'in') {
      const amtEl = document.getElementById('daily-quick-amt');
      const srcEl = document.getElementById('daily-quick-source');
      const amount = parseFloat(amtEl?.value || 0);
      if (isNaN(amount) || amount <= 0) {
        showToast('Please enter a valid amount (e.g. 500).', 'error');
        amtEl?.focus();
        return;
      }
      const normalizedAcc = account === 'bKash' ? 'bKash' : (account === 'Nagad' ? 'Nagad' : 'Cash');
      const isOut = txType === 'out';
      const source = (srcEl?.value || '').trim() || `${isOut ? 'Expense' : 'Quick'} ${normalizedAcc}`;
      const today = typeof getBDTodayISO === 'function' ? getBDTodayISO() : new Date().toISOString().slice(0, 10);
      const recordObj = {
        id: Date.now(),
        type: isOut ? 'out' : 'in',
        account: normalizedAcc,
        amount,
        amount_history: [isOut ? -amount : amount],
        date: today,
        source,
        ref: '',
        notes: '',
        updated_at: new Date().toISOString()
      };
      if (amtEl) amtEl.value = '';
      if (srcEl) srcEl.value = '';
      await saveCashRecord(recordObj);
    }

    async function subtractFromCashEntry(recordId) {
      const rec = allCashRecords.find(r => Number(r.id) === Number(recordId));
      if (!rec) return;
      const prevAmt = parseFloat(rec.amount || 0);
      const input = prompt(`Subtract expense (৳) from ${rec.source || rec.account}:\nAvailable: ৳ ${formatBDT(prevAmt)}`);
      if (input === null) return;
      const subAmt = parseFloat(input);
      if (isNaN(subAmt) || subAmt <= 0) {
        showToast('Please enter a valid positive expense amount.', 'error');
        return;
      }
      const hist = Array.isArray(rec.amount_history) && rec.amount_history.length > 0
        ? rec.amount_history.slice()
        : (prevAmt > 0 ? [prevAmt] : []);
      hist.push(-subAmt);
      const newTotal = prevAmt - subAmt;
      const updated = {
        ...rec,
        amount: newTotal,
        amount_history: hist,
        updated_at: new Date().toISOString()
      };
      await saveCashRecord(updated);
      showToast(`Subtracted ৳ ${formatBDT(subAmt)} • Remaining: ৳ ${formatBDT(newTotal)}`, 'success');
    }

    async function addMoreToCashEntry(recordId) {
      const rec = allCashRecords.find(r => Number(r.id) === Number(recordId));
      if (!rec) return;
      const prevAmt = parseFloat(rec.amount || 0);
      const input = prompt(`Add more amount (৳) to ${rec.source || rec.account}:\nCurrent: ৳ ${formatBDT(prevAmt)}`);
      if (input === null) return;
      const addAmt = parseFloat(input);
      if (isNaN(addAmt) || addAmt <= 0) {
        showToast('Please enter a valid positive amount.', 'error');
        return;
      }
      const hist = Array.isArray(rec.amount_history) && rec.amount_history.length > 0
        ? rec.amount_history.slice()
        : (prevAmt > 0 ? [prevAmt] : []);
      hist.push(addAmt);
      const newTotal = prevAmt + addAmt;
      const updated = {
        ...rec,
        amount: newTotal,
        amount_history: hist,
        updated_at: new Date().toISOString()
      };
      await saveCashRecord(updated);
      showToast(`Updated: ${hist.map(v => formatBDT(v)).join(' + ')} = ৳ ${formatBDT(newTotal)}`, 'success');
    }

    async function editCashHistoryItem(recordId, itemIndex) {
      const rec = allCashRecords.find(r => Number(r.id) === Number(recordId));
      if (!rec || !Array.isArray(rec.amount_history) || itemIndex < 0 || itemIndex >= rec.amount_history.length) return;
      const curVal = parseFloat(rec.amount_history[itemIndex] || 0);
      const input = prompt(`Edit entry #${itemIndex + 1} (Enter 0 to remove):`, String(curVal));
      if (input === null) return;
      const newVal = parseFloat(input.trim());
      if (isNaN(newVal) || newVal < 0) {
        showToast('Please enter a valid amount.', 'error');
        return;
      }
      const hist = rec.amount_history.slice();
      if (newVal === 0) {
        if (hist.length <= 1) {
          showToast('Cannot remove the only remaining entry.', 'error');
          return;
        }
        hist.splice(itemIndex, 1);
      } else {
        hist[itemIndex] = newVal;
      }
      const newTotal = hist.reduce((s, v) => s + parseFloat(v || 0), 0);
      const updated = {
        ...rec,
        amount: newTotal,
        amount_history: hist,
        updated_at: new Date().toISOString()
      };
      await saveCashRecord(updated);
    }

    async function inlineAddCashAccount(account) {
      const normalizedAcc = account === 'bKash' ? 'bKash' : (account === 'Nagad' ? 'Nagad' : 'Cash');
      const inputId = normalizedAcc === 'bKash' ? 'inline-add-bkash' : (normalizedAcc === 'Nagad' ? 'inline-add-nagad' : 'inline-add-cash');
      const inputEl = document.getElementById(inputId);
      const amount = parseFloat(inputEl?.value || 0);
      if (isNaN(amount) || amount <= 0) {
        showToast('Please enter a valid amount (e.g. 300).', 'error');
        inputEl?.focus();
        return;
      }
      const today = typeof getBDTodayISO === 'function' ? getBDTodayISO() : new Date().toISOString().slice(0, 10);
      const recordObj = {
        id: Date.now(),
        type: 'in',
        account: normalizedAcc,
        amount,
        date: today,
        source: `Quick ${normalizedAcc} Add`,
        ref: '',
        notes: '',
        updated_at: new Date().toISOString()
      };
      if (inputEl) inputEl.value = '';
      await saveCashRecord(recordObj);
      if (typeof logActivity === 'function') {
        logActivity(`Added ${recordObj.account}`, `৳ ${formatBDT(amount)}`, `Updated ${recordObj.account} balance`);
      }
    }

    async function saveCashRecord(data) {
      if (!data.id) data.id = Date.now();
      data.amount = parseFloat(data.amount || 0);

      // 1. Firebase Cloud Sync
      if (rtdb) {
        try {
          await rtdb.ref('cashbook/' + data.id).set(data);
        } catch (err) {
          console.warn('Firebase cash save error:', err);
        }
      }

      // 2. Local memory update
      const idx = allCashRecords.findIndex(r => Number(r.id) === Number(data.id));
      if (idx !== -1) {
        allCashRecords[idx] = data;
      } else {
        allCashRecords.unshift(data);
      }
      saveCashToLocalStorage(allCashRecords);
      updateCashbookUI();

      const typeLabel = data.type === 'in' ? 'Inflow' : 'Outflow';
      showToast(`✅ ৳${formatBDT(data.amount)} (${data.account}) ${typeLabel} saved successfully!`);
      return true;
    }

    async function deleteCashRecord(id) {
      const targetId = Number(id);
      const rec = allCashRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      const desc = rec.source ? `"${rec.source}"` : `${rec.account}`;
      if (!confirm(`Are you sure you want to delete this ${desc} entry of ৳${formatBDT(rec.amount)}?`)) {
        return;
      }

      // 1. Delete from Firebase
      if (rtdb) {
        try {
          await rtdb.ref('cashbook/' + targetId).remove();
        } catch (err) {
          console.warn('Firebase cash delete error:', err);
        }
      }

      allCashRecords = allCashRecords.filter(r => Number(r.id) !== targetId);
      saveCashToLocalStorage(allCashRecords);
      updateCashbookUI();
      showToast('🗑️ Entry deleted');
    }

    function exportCashbookCSV() {
      if (allCashRecords.length === 0) {
        alert('No Cash or bKash transactions available to export.');
        return;
      }

      let csv = '﻿SL,Date,Account,Type,Source / Details,Reference / TrxID,Inflow (BDT),Outflow (BDT),Notes\r\n';

      allCashRecords.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'in';
        const inAmt = type === 'in' ? amt : 0;
        const outAmt = type === 'out' ? amt : 0;
        csv += `${idx + 1},"${r.date || ''}","${r.account || ''}","${type === 'in' ? 'Inflow' : 'Outflow'}","${(r.source || '').replace(/"/g, '""')}","${(r.ref || '').replace(/"/g, '""')}",${inAmt},${outAmt},"${(r.notes || '').replace(/"/g, '""')}"\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Cash_bKash_Register_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 Cash & bKash CSV downloaded');
    }


    // ==========================================================================
    // EXPENSE TRACKER STATE & METHODS
    // ==========================================================================
    let allExpenseRecords = [];
    let currentExpenseFilter = 'all';
    const EXPENSE_STORAGE_KEY = 'offside_expense_records_v1';

    function saveExpenseToLocalStorage(records) {
      try {
        localStorage.setItem(EXPENSE_STORAGE_KEY, JSON.stringify(records));
      } catch (err) {
        console.error('Expense LocalStorage write failed:', err);
      }
    }

    function loadExpenseFromLocalStorage() {
      try {
        const raw = localStorage.getItem(EXPENSE_STORAGE_KEY);
        if (raw !== null) {
          return JSON.parse(raw);
        }
      } catch (err) {
        console.error('Expense LocalStorage read failed:', err);
      }
      return [];
    }

    function initExpenseRealtime() {
      if (!activeUnlockedUid) return;
      allExpenseRecords = loadExpenseFromLocalStorage() || [];
      updateExpenseUI();

      if (rtdb) {
        rtdb.ref('expenses').on('value', (snapshot) => {
          const val = snapshot.val();
          let list = [];
          if (val) {
            if (Array.isArray(val)) {
              list = val.filter(item => item != null);
            } else if (typeof val === 'object') {
              list = Object.values(val);
            }
            list.sort((a, b) => Number(b.id || 0) - Number(a.id || 0));
          }
          allExpenseRecords = list;
          saveExpenseToLocalStorage(allExpenseRecords);
          updateExpenseUI();
        }, (err) => {
          console.warn('Firebase expense sync error:', err);
          handleRealtimePermissionError(err);
        });
      }
    }

    function updateExpenseUI() {
      let totalExp = 0;
      let todayExp = 0;
      let monthExp = 0;
      const catMap = {};

      const now = new Date();
      const todayStr = formatLocalDateISO(now);
      const curMonth = todayStr.substring(0, 7); // YYYY-MM

      allExpenseRecords.forEach(r => {
        const amt = parseFloat(r.amount || 0);
        totalExp += amt;

        if (r.date === todayStr) {
          todayExp += amt;
        }

        if (r.date && r.date.startsWith(curMonth)) {
          monthExp += amt;
        }

        const cat = r.category || 'Other Expenses';
        catMap[cat] = (catMap[cat] || 0) + amt;
      });

      // Find top category
      let topCat = 'None';
      let topCatAmt = 0;
      for (const [c, a] of Object.entries(catMap)) {
        if (a > topCatAmt) {
          topCatAmt = a;
          topCat = c;
        }
      }

      // Update Expense KPIs
      const elTotalAmt = document.getElementById('exp-total-amount');
      if (elTotalAmt) elTotalAmt.textContent = formatBDT(totalExp);
      const elTotalCount = document.getElementById('exp-total-count');
      if (elTotalCount) elTotalCount.textContent = allExpenseRecords.length;

      const elMonthAmt = document.getElementById('exp-month-amount');
      if (elMonthAmt) elMonthAmt.textContent = formatBDT(monthExp);

      const elTodayAmt = document.getElementById('exp-today-amount');
      if (elTodayAmt) elTodayAmt.textContent = formatBDT(todayExp);

      const elTopCat = document.getElementById('exp-top-category');
      if (elTopCat) elTopCat.textContent = topCat;
      const elTopCatAmt = document.getElementById('exp-top-category-amount');
      if (elTopCatAmt) elTopCatAmt.textContent = formatBDT(topCatAmt);

      // Update Master Nav badge
      const elNavExp = document.getElementById('nav-badge-expense-total');
      if (elNavExp) elNavExp.textContent = `Expense: ৳ ${formatBDT(totalExp)}`;

      renderExpenseTable();
      // Sync Total Funds in Cash & bKash Register so all expenses deduct from Total Funds
      updateCashbookUI();
    }

    function setExpenseFilter(catFilter, btnElem) {
      currentExpenseFilter = catFilter;
      document.querySelectorAll('#view-expense-tracker .filter-pill').forEach(b => b.classList.remove('active'));
      if (btnElem) btnElem.classList.add('active');
      renderExpenseTable();
    }

    function filterExpenses() {
      renderExpenseTable();
    }

    function getCategoryBadge(cat) {
      if (!cat) return '<span class="cat-badge other">Other Expenses</span>';
      const c = String(cat).toLowerCase();
      if (c.includes('packaging') || c.includes('poly')) return `<span class="cat-badge pkg">${escapeHtml(cat)}</span>`;
      if (c.includes('delivery') || c.includes('courier')) return `<span class="cat-badge deliv">${escapeHtml(cat)}</span>`;
      if (c.includes('stock') || c.includes('fabric')) return `<span class="cat-badge stock">${escapeHtml(cat)}</span>`;
      if (c.includes('boosting') || c.includes('ads')) return `<span class="cat-badge ads">${escapeHtml(cat)}</span>`;
      if (c.includes('rent')) return `<span class="cat-badge rent">${escapeHtml(cat)}</span>`;
      if (c.includes('electricity') || c.includes('internet') || c.includes('wifi')) return `<span class="cat-badge util">${escapeHtml(cat)}</span>`;
      if (c.includes('salary') || c.includes('staff')) return `<span class="cat-badge staff">${escapeHtml(cat)}</span>`;
      if (c.includes('tea') || c.includes('refresh')) return `<span class="cat-badge tea">${escapeHtml(cat)}</span>`;
      return `<span class="cat-badge other">${escapeHtml(cat)}</span>`;
    }

    function renderExpenseTable() {
      const tbody = document.getElementById('expense-table-body');
      const emptyState = document.getElementById('expense-empty-placeholder');
      if (!tbody) return;
      tbody.innerHTML = '';

      const query = (document.getElementById('exp-search-input')?.value || '').trim().toLowerCase();
      const sortVal = document.getElementById('exp-sort-select')?.value || 'date-desc';

      const elFilterAll = document.getElementById('exp-filter-count-all');
      if (elFilterAll) elFilterAll.textContent = allExpenseRecords.length;

      let filtered = allExpenseRecords.filter(r => {
        const cat = r.category || '';
        const acc = r.account || 'Cash';

        if (currentExpenseFilter !== 'all') {
          if (currentExpenseFilter === 'Cash' && !acc.toLowerCase().includes('cash')) return false;
          else if (currentExpenseFilter === 'bKash' && !acc.toLowerCase().includes('bkash')) return false;
          else if (!currentExpenseFilter.includes('Cash') && !currentExpenseFilter.includes('bKash')) {
            if (!cat.toLowerCase().includes(currentExpenseFilter.toLowerCase())) return false;
          }
        }

        if (query) {
          const mDesc = (r.description || '').toLowerCase().includes(query);
          const mCat = cat.toLowerCase().includes(query);
          const mVoucher = (r.voucher || '').toLowerCase().includes(query);
          const mNotes = (r.notes || '').toLowerCase().includes(query);
          const mAcc = acc.toLowerCase().includes(query);
          if (!mDesc && !mCat && !mVoucher && !mNotes && !mAcc) return false;
        }

        return true;
      });

      filtered.sort((a, b) => {
        if (sortVal === 'date-desc') return new Date(b.date || 0) - new Date(a.date || 0);
        if (sortVal === 'date-asc') return new Date(a.date || 0) - new Date(b.date || 0);
        if (sortVal === 'amount-desc') return parseFloat(b.amount || 0) - parseFloat(a.amount || 0);
        if (sortVal === 'amount-asc') return parseFloat(a.amount || 0) - parseFloat(b.amount || 0);
        return 0;
      });

      if (filtered.length === 0) {
        if (emptyState) emptyState.style.display = 'block';
        return;
      }
      if (emptyState) emptyState.style.display = 'none';

      filtered.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const acc = r.account || 'Cash';
        const accLower = acc.toLowerCase();

        let accBadge = `<span class="account-badge cash"><i class="fa-solid fa-money-bill-wave"></i> ${escapeHtml(acc)}</span>`;
        if (accLower.includes('bkash')) {
          accBadge = `<span class="account-badge bkash"><i class="fa-solid fa-mobile-screen"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('nagad')) {
          accBadge = `<span class="account-badge nagad"><i class="fa-solid fa-fire-flame-curved"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('rocket')) {
          accBadge = `<span class="account-badge rocket"><i class="fa-solid fa-bolt"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('bank')) {
          accBadge = `<span class="account-badge bank"><i class="fa-solid fa-building-columns"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('total') || accLower.includes('fund')) {
          accBadge = `<span class="account-badge bank" style="background: rgba(212, 175, 55, 0.16); color: var(--gold-primary); border-color: rgba(212, 175, 55, 0.35);"><i class="fa-solid fa-vault"></i> ${escapeHtml(acc)}</span>`;
        }

        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td class="text-center" style="color: var(--text-dim); font-size: 0.78rem;">${idx + 1}</td>
          <td style="white-space: nowrap; font-size: 0.82rem; color: var(--text-table-head);">
            <i class="fa-regular fa-calendar" style="color: var(--text-dim); margin-right: 4px;"></i>
            ${formatDateDisplay(r.date)}
          </td>
          <td>${getCategoryBadge(r.category)}</td>
          <td>
            <div style="font-weight: 600; color: var(--text-main);">${escapeHtml(r.description || '-')}</div>
            ${r.notes ? `<div style="font-size: 0.75rem; color: var(--text-muted);">${escapeHtml(r.notes)}</div>` : ''}
          </td>
          <td>${accBadge}</td>
          <td style="font-family: 'Outfit', sans-serif; font-size: 0.82rem; color: var(--text-muted);">
            ${r.voucher ? escapeHtml(r.voucher) : '-'}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-red); font-weight: 700;">
            ৳ ${formatBDT(amt)}
          </td>
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              <button class="action-btn" onclick="openExpenseEditModal(${r.id})" title="Edit">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteExpenseRecord(${r.id})" title="Delete">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function openExpenseModal() {
      document.getElementById('expense-entry-form').reset();
      document.getElementById('exp-form-id').value = '';
      document.getElementById('expense-modal-title').innerHTML = `
        <i class="fa-solid fa-receipt" style="color: #f87171;"></i>
        <span>Add Business Expense</span>
      `;
      document.getElementById('exp-form-date').value = new Date().toISOString().split('T')[0];
      document.getElementById('expense-entry-modal').classList.add('active');
    }

    function closeExpenseModal() {
      document.getElementById('expense-entry-modal').classList.remove('active');
    }

    function openExpenseEditModal(id) {
      const rec = allExpenseRecords.find(r => Number(r.id) === Number(id));
      if (!rec) return;

      document.getElementById('exp-form-id').value = rec.id;
      document.getElementById('exp-form-category').value = rec.category || 'Other Expenses';
      document.getElementById('exp-form-amount').value = rec.amount || 0;
      document.getElementById('exp-form-date').value = rec.date || new Date().toISOString().split('T')[0];
      document.getElementById('exp-form-account').value = rec.account || 'Cash';
      document.getElementById('exp-form-voucher').value = rec.voucher || '';
      document.getElementById('exp-form-desc').value = rec.description || '';
      document.getElementById('exp-form-notes').value = rec.notes || '';

      document.getElementById('expense-modal-title').innerHTML = `
        <i class="fa-solid fa-pen-to-square" style="color: #f87171;"></i>
        <span>Edit Business Expense</span>
      `;

      document.getElementById('expense-entry-modal').classList.add('active');
    }

    async function handleExpenseFormSubmit(e) {
      e.preventDefault();
      const idVal = document.getElementById('exp-form-id').value;
      const category = document.getElementById('exp-form-category').value;
      const amount = parseFloat(document.getElementById('exp-form-amount').value || 0);
      const date = document.getElementById('exp-form-date').value;
      const account = document.getElementById('exp-form-account').value;
      const voucher = document.getElementById('exp-form-voucher').value.trim();
      const description = document.getElementById('exp-form-desc').value.trim();
      const notes = document.getElementById('exp-form-notes').value.trim();

      const recordObj = {
        id: idVal ? Number(idVal) : Date.now(),
        category,
        amount,
        date,
        account,
        voucher,
        description,
        notes,
        created_at: new Date().toISOString()
      };

      await saveExpenseRecord(recordObj);
      closeExpenseModal();
    }

    async function saveExpenseRecord(data) {
      if (!data.id) data.id = Date.now();
      data.amount = parseFloat(data.amount || 0);

      // 1. Firebase Cloud Sync
      if (rtdb) {
        try {
          await rtdb.ref('expenses/' + data.id).set(data);
        } catch (err) {
          console.warn('Firebase expense save error:', err);
        }
      }

      // 2. Local memory update
      const idx = allExpenseRecords.findIndex(r => Number(r.id) === Number(data.id));
      if (idx !== -1) {
        allExpenseRecords[idx] = data;
      } else {
        allExpenseRecords.unshift(data);
      }
      saveExpenseToLocalStorage(allExpenseRecords);
      updateExpenseUI();

      showToast(`✅ Expense of ৳${formatBDT(data.amount)} (${data.category}) saved!`);
      return true;
    }

    async function deleteExpenseRecord(id) {
      const targetId = Number(id);
      const rec = allExpenseRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      const desc = rec.description ? `"${rec.description}"` : `${rec.category}`;
      if (!confirm(`Are you sure you want to delete this expense of ৳${formatBDT(rec.amount)} (${desc})?`)) {
        return;
      }

      // 1. Delete from Firebase
      if (rtdb) {
        try {
          await rtdb.ref('expenses/' + targetId).remove();
        } catch (err) {
          console.warn('Firebase expense delete error:', err);
        }
      }

      allExpenseRecords = allExpenseRecords.filter(r => Number(r.id) !== targetId);
      saveExpenseToLocalStorage(allExpenseRecords);
      updateExpenseUI();
      showToast('🗑️ Expense deleted');
    }

    function exportExpenseCSV() {
      if (allExpenseRecords.length === 0) {
        alert('No expense entries available to export.');
        return;
      }

      let csv = '﻿SL,Date,Category,Description,Paid Account,Voucher / Memo,Amount (BDT),Notes\r\n';

      allExpenseRecords.forEach((r, idx) => {
        csv += `${idx + 1},"${r.date || ''}","${(r.category || '').replace(/"/g, '""')}","${(r.description || '').replace(/"/g, '""')}","${r.account || ''}","${(r.voucher || '').replace(/"/g, '""')}",${r.amount || 0},"${(r.notes || '').replace(/"/g, '""')}"\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Exports_Expenses_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 Expense CSV downloaded');
    }


    // ==========================================================================
    // ==========================================================================
    // PARTNER FUND (4 PARTNERS FRIDAY CONTRIBUTION & EXPENSE LEDGER)
    // ==========================================================================
    let allPartnerRecords = [];
    let currentPartnerFilter = 'all';
    const PARTNER_STORAGE_KEY = 'offside_partner_fund_records_v1';
    const PARTNER_PHONES_KEY = 'offside_partner_phones_v1';

    let partnerPhoneNumbers = {
      'Ifty': '',
      'Ratul': '',
      'Hasib': '',
      'Tanjir': ''
    };

    function savePartnerToLocalStorage(records) {
      try {
        localStorage.setItem(PARTNER_STORAGE_KEY, JSON.stringify(records));
      } catch (err) {
        console.error('Partner LocalStorage write failed:', err);
      }
    }

    function loadPartnerFromLocalStorage() {
      try {
        const raw = localStorage.getItem(PARTNER_STORAGE_KEY);
        if (raw !== null) {
          return JSON.parse(raw);
        }
      } catch (err) {
        console.error('Partner LocalStorage read failed:', err);
      }
      return [];
    }

    function loadPartnerPhonesFromLocalStorage() {
      try {
        const raw = localStorage.getItem(PARTNER_PHONES_KEY);
        if (raw) {
          return Object.assign({}, partnerPhoneNumbers, JSON.parse(raw));
        }
      } catch (e) {
        console.error('Error loading partner phones:', e);
      }
      return partnerPhoneNumbers;
    }

    function savePartnerPhonesToLocalStorage(phones) {
      try {
        localStorage.setItem(PARTNER_PHONES_KEY, JSON.stringify(phones));
      } catch (e) {
        console.error('Error saving partner phones:', e);
      }
    }

    function openPartnerPhonesModal() {
      document.getElementById('input-phone-ifty').value = partnerPhoneNumbers['Ifty'] || '';
      document.getElementById('input-phone-ratul').value = partnerPhoneNumbers['Ratul'] || '';
      document.getElementById('input-phone-hasib').value = partnerPhoneNumbers['Hasib'] || '';
      document.getElementById('input-phone-tanjir').value = partnerPhoneNumbers['Tanjir'] || '';
      document.getElementById('partner-phones-modal').classList.add('active');
    }

    function closePartnerPhonesModal() {
      document.getElementById('partner-phones-modal').classList.remove('active');
    }

    async function handleSavePartnerPhones(e) {
      e.preventDefault();
      partnerPhoneNumbers['Ifty'] = document.getElementById('input-phone-ifty').value.trim();
      partnerPhoneNumbers['Ratul'] = document.getElementById('input-phone-ratul').value.trim();
      partnerPhoneNumbers['Hasib'] = document.getElementById('input-phone-hasib').value.trim();
      partnerPhoneNumbers['Tanjir'] = document.getElementById('input-phone-tanjir').value.trim();

      savePartnerPhonesToLocalStorage(partnerPhoneNumbers);

      // Sync to Firebase Realtime Database
      if (rtdb) {
        try {
          await rtdb.ref('partner_phones').set(partnerPhoneNumbers);
        } catch (err) {
          console.warn('Firebase partner phones save error:', err);
        }
      }

      updatePartnerPhonesUI();
      closePartnerPhonesModal();
      showToast('✅ Partners WhatsApp numbers saved!');
    }

    function updatePartnerPhonesUI() {
      ['Ifty', 'Ratul', 'Hasib', 'Tanjir'].forEach(name => {
        const phone = partnerPhoneNumbers[name] || '';
        const key = name.toLowerCase();
        const valElem = document.getElementById(`partner-phone-val-${key}`);
        if (valElem) {
          valElem.textContent = phone ? phone : '+ Add Number';
          valElem.style.color = phone ? 'var(--accent-wa)' : 'var(--text-dim)';
        }
      });
    }



    function formatLocalDateISO(d) {
      const y = d.getFullYear();
      const m = String(d.getMonth() + 1).padStart(2, '0');
      const day = String(d.getDate()).padStart(2, '0');
      return `${y}-${m}-${day}`;
    }

    // Smart Friday Calculations: returns YYYY-MM-DD of current or upcoming Friday
    function getActiveFridayDate() {
      const now = new Date();
      const currentDay = now.getDay(); // 0: Sun, 1: Mon, 2: Tue, 3: Wed, 4: Thu, 5: Fri, 6: Sat
      // If Sun to Fri (0 to 5): Active Friday is upcoming or today (5 - currentDay days)
      // If Sat (6): Active Friday was yesterday (-1 day)
      const diff = (currentDay <= 5) ? (5 - currentDay) : -1;
      const fDate = new Date(now);
      fDate.setDate(now.getDate() + diff);
      return formatLocalDateISO(fDate);
    }

    function formatFridayEnglish(dateStr) {
      if (!dateStr) return '';
      try {
        const parts = dateStr.split('-');
        if (parts.length === 3) {
          const year = parts[0];
          const monthIdx = parseInt(parts[1], 10) - 1;
          const day = String(parseInt(parts[2], 10)).padStart(2, '0');
          const monthsEn = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
          return `Fri, ${day} ${monthsEn[monthIdx] || parts[1]} ${year}`;
        }
      } catch (e) {}
      return dateStr + ' (Friday)';
    }

    // Populate Friday-Only Dropdown (Strictly Fridays only)
    function populateFridayOptions(selectedVal) {
      const selectElem = document.getElementById('partner-form-friday-select');
      if (!selectElem) return;

      const activeFriday = getActiveFridayDate();
      const parts = activeFriday.split('-');
      const activeDateObj = new Date(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10));

      // Generate: 4 future Fridays, active Friday, and 12 past Fridays
      const fridayList = [];
      for (let offset = 4; offset >= -12; offset--) {
        const d = new Date(activeDateObj);
        d.setDate(activeDateObj.getDate() + (offset * 7));
        const iso = formatLocalDateISO(d);

        let tag = '';
        if (offset === 0) tag = ' [This Week]';
        else if (offset === -1) tag = ' [Last Week]';
        else if (offset === 1) tag = ' [Next Week]';

        fridayList.push({
          dateStr: iso,
          label: `${formatFridayEnglish(iso)}${tag}`,
          isCurrent: (offset === 0)
        });
      }

      // If an existing record has an older Friday date not in list, prepend it
      if (selectedVal && !fridayList.some(f => f.dateStr === selectedVal)) {
        fridayList.unshift({
          dateStr: selectedVal,
          label: formatFridayEnglish(selectedVal),
          isCurrent: false
        });
      }

      selectElem.innerHTML = '';
      fridayList.forEach(item => {
        const opt = document.createElement('option');
        opt.value = item.dateStr;
        opt.textContent = item.label;
        if (selectedVal) {
          if (item.dateStr === selectedVal) opt.selected = true;
        } else if (item.isCurrent) {
          opt.selected = true;
        }
        selectElem.appendChild(opt);
      });
    }

    function initPartnerRealtime() {
      if (!activeUnlockedUid) return;
      allPartnerRecords = loadPartnerFromLocalStorage() || [];
      partnerPhoneNumbers = loadPartnerPhonesFromLocalStorage();
      updatePartnerPhonesUI();
      updatePartnerUI();

      if (rtdb) {
        // 1. Listen for Partner Fund Transactions
        rtdb.ref('partner_fund').on('value', (snapshot) => {
          const val = snapshot.val();
          let list = [];
          if (val) {
            if (Array.isArray(val)) {
              list = val.filter(item => item != null);
            } else if (typeof val === 'object') {
              list = Object.values(val);
            }
            list.sort((a, b) => Number(b.id || 0) - Number(a.id || 0));
          }
          allPartnerRecords = list;
          savePartnerToLocalStorage(allPartnerRecords);
          updatePartnerUI();
        }, (err) => {
          console.warn('Firebase partner fund sync error:', err);
          handleRealtimePermissionError(err);
        });

        // 2. Listen for Partner WhatsApp Phone Numbers across all devices
        rtdb.ref('partner_phones').on('value', (snapshot) => {
          const val = snapshot.val();
          if (val && typeof val === 'object') {
            partnerPhoneNumbers = Object.assign({}, partnerPhoneNumbers, val);
            savePartnerPhonesToLocalStorage(partnerPhoneNumbers);
            updatePartnerPhonesUI();
          }
        }, (err) => {
          console.warn('Firebase partner phones sync error:', err);
          handleRealtimePermissionError(err);
        });
      }
    }

    function updatePartnerUI() {
      let totalDep = 0;
      let totalSpent = 0;

      const partnerTotals = {
        'Ifty': 0,
        'Ratul': 0,
        'Hasib': 0,
        'Tanjir': 0
      };

      const partnerLastDates = {
        'Ifty': '-',
        'Ratul': '-',
        'Hasib': '-',
        'Tanjir': '-'
      };

      const activeFri = getActiveFridayDate();
      const activeFridayPaidPartners = new Set();

      allPartnerRecords.forEach(r => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'deposit';
        const pName = r.partner || '';

        if (type === 'deposit') {
          totalDep += amt;
          if (partnerTotals.hasOwnProperty(pName)) {
            partnerTotals[pName] += amt;
            if (partnerLastDates[pName] === '-' || new Date(r.date) > new Date(partnerLastDates[pName])) {
              partnerLastDates[pName] = r.date;
            }
          }
          if (r.date === activeFri) {
            activeFridayPaidPartners.add(pName);
          }
        } else {
          totalSpent += amt;
        }
      });

      const netBalance = totalDep - totalSpent;

      // Update KPIs
      const elTotDep = document.getElementById('partner-kpi-total-deposit');
      if (elTotDep) elTotDep.textContent = formatBDT(totalDep);

      const elTotSpent = document.getElementById('partner-kpi-total-spent');
      if (elTotSpent) elTotSpent.textContent = formatBDT(totalSpent);

      const elNetBal = document.getElementById('partner-kpi-net-balance');
      if (elNetBal) elNetBal.textContent = formatBDT(netBalance);

      const elFriStatus = document.getElementById('partner-kpi-friday-status');
      if (elFriStatus) elFriStatus.textContent = `${activeFridayPaidPartners.size}/4`;

      const elFriDate = document.getElementById('partner-kpi-friday-date');
      if (elFriDate) elFriDate.textContent = formatFridayEnglish(activeFri);

      // Update Individual Member Cards Total & Last Date
      const elIftyTot = document.getElementById('partner-stat-ifty-total');
      if (elIftyTot) elIftyTot.textContent = `৳ ${formatBDT(partnerTotals['Ifty'])}`;
      const elIftyLast = document.getElementById('partner-stat-ifty-last');
      if (elIftyLast) elIftyLast.textContent = partnerLastDates['Ifty'] !== '-' ? formatDateDisplay(partnerLastDates['Ifty']) : '-';

      const elRatulTot = document.getElementById('partner-stat-ratul-total');
      if (elRatulTot) elRatulTot.textContent = `৳ ${formatBDT(partnerTotals['Ratul'])}`;
      const elRatulLast = document.getElementById('partner-stat-ratul-last');
      if (elRatulLast) elRatulLast.textContent = partnerLastDates['Ratul'] !== '-' ? formatDateDisplay(partnerLastDates['Ratul']) : '-';

      const elHasibTot = document.getElementById('partner-stat-hasib-total');
      if (elHasibTot) elHasibTot.textContent = `৳ ${formatBDT(partnerTotals['Hasib'])}`;
      const elHasibLast = document.getElementById('partner-stat-hasib-last');
      if (elHasibLast) elHasibLast.textContent = partnerLastDates['Hasib'] !== '-' ? formatDateDisplay(partnerLastDates['Hasib']) : '-';

      const elTanjirTot = document.getElementById('partner-stat-tanjir-total');
      if (elTanjirTot) elTanjirTot.textContent = `৳ ${formatBDT(partnerTotals['Tanjir'])}`;
      const elTanjirLast = document.getElementById('partner-stat-tanjir-last');
      if (elTanjirLast) elTanjirLast.textContent = partnerLastDates['Tanjir'] !== '-' ? formatDateDisplay(partnerLastDates['Tanjir']) : '-';

      // Update Friday Payment Status Badge & WhatsApp Button for each partner
      ['Ifty', 'Ratul', 'Hasib', 'Tanjir'].forEach(name => {
        const key = name.toLowerCase();
        const isPaid = activeFridayPaidPartners.has(name);
        const pillElem = document.getElementById(`partner-friday-badge-${key}`);
        const btnWa = document.getElementById(`partner-wa-btn-${key}`);

        if (pillElem) {
          if (isPaid) {
            pillElem.className = 'partner-friday-status-pill paid';
            pillElem.innerHTML = `<i class="fa-solid fa-circle-check"></i> <span>This Friday: ৳250 Paid</span>`;
          } else {
            pillElem.className = 'partner-friday-status-pill due';
            pillElem.innerHTML = `<i class="fa-solid fa-clock"></i> <span>This Friday: ৳250 Due</span>`;
          }
        }

        if (btnWa) {
          if (isPaid) {
            btnWa.style.opacity = '0.65';
            btnWa.title = 'Already paid ৳250 for this Friday';
          } else {
            btnWa.style.opacity = '1';
            btnWa.title = 'Send Thursday WhatsApp Reminder';
          }
        }
      });

      // Update Nav Badge
      const elNavPart = document.getElementById('nav-badge-partner-balance');
      if (elNavPart) elNavPart.textContent = `Fund: ৳ ${formatBDT(netBalance)}`;

      renderPartnerTable();
    }

    function setPartnerFilter(fVal, btnElem) {
      currentPartnerFilter = fVal;
      document.querySelectorAll('#view-partner-fund .filter-pill').forEach(b => b.classList.remove('active'));
      if (btnElem) btnElem.classList.add('active');
      renderPartnerTable();
    }

    function filterPartnerFund() {
      renderPartnerTable();
    }

    function getPartnerBadge(name) {
      if (!name) return '<span class="partner-badge">-</span>';
      const n = name.trim();
      const nLower = n.toLowerCase();

      if (nLower.includes('ifty')) {
        return `<span class="partner-badge ifty"><i class="fa-solid fa-user-tie"></i> Ifty</span>`;
      } else if (nLower.includes('ratul')) {
        return `<span class="partner-badge ratul"><i class="fa-solid fa-user-astronaut"></i> Ratul</span>`;
      } else if (nLower.includes('hasib')) {
        return `<span class="partner-badge hasib"><i class="fa-solid fa-user-ninja"></i> Hasib</span>`;
      } else if (nLower.includes('tanjir')) {
        return `<span class="partner-badge tanjir"><i class="fa-solid fa-user-gear"></i> Tanjir</span>`;
      } else {
        return `<span class="partner-badge fund-expense"><i class="fa-solid fa-handshake"></i> ${escapeHtml(name)}</span>`;
      }
    }

    function renderPartnerTable() {
      const tbody = document.getElementById('partner-table-body');
      const emptyState = document.getElementById('partner-empty-state');
      if (!tbody) return;
      tbody.innerHTML = '';

      const query = (document.getElementById('partner-search-input')?.value || '').toLowerCase().trim();
      const sortVal = document.getElementById('partner-sort-select')?.value || 'date-desc';

      let countAll = 0;
      allPartnerRecords.forEach(r => countAll++);
      const elCountAll = document.getElementById('partner-filter-count-all');
      if (elCountAll) elCountAll.textContent = countAll;

      let filtered = allPartnerRecords.filter(r => {
        const type = r.type || 'deposit';
        const pName = r.partner || '';

        if (currentPartnerFilter !== 'all') {
          if (currentPartnerFilter === 'deposit' && type !== 'deposit') return false;
          else if (currentPartnerFilter === 'expense' && type !== 'expense') return false;
          else if (!currentPartnerFilter.includes('deposit') && !currentPartnerFilter.includes('expense')) {
            if (!pName.toLowerCase().includes(currentPartnerFilter.toLowerCase())) return false;
          }
        }

        if (query) {
          const mName = pName.toLowerCase().includes(query);
          const mDesc = (r.description || '').toLowerCase().includes(query);
          const mMethod = (r.method || '').toLowerCase().includes(query);
          if (!mName && !mDesc && !mMethod) return false;
        }

        return true;
      });

      filtered.sort((a, b) => {
        if (sortVal === 'date-desc') return new Date(b.date || 0) - new Date(a.date || 0);
        if (sortVal === 'date-asc') return new Date(a.date || 0) - new Date(b.date || 0);
        if (sortVal === 'amount-desc') return parseFloat(b.amount || 0) - parseFloat(a.amount || 0);
        if (sortVal === 'amount-asc') return parseFloat(a.amount || 0) - parseFloat(b.amount || 0);
        return 0;
      });

      if (filtered.length === 0) {
        if (emptyState) emptyState.style.display = 'block';
        return;
      }
      if (emptyState) emptyState.style.display = 'none';

      filtered.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'deposit';
        const method = r.method || 'bKash';
        const mLower = method.toLowerCase();

        let methodBadge = `<span class="account-badge cash"><i class="fa-solid fa-money-bill-wave"></i> ${escapeHtml(method)}</span>`;
        if (mLower.includes('bkash')) {
          methodBadge = `<span class="account-badge bkash"><i class="fa-solid fa-mobile-screen"></i> ${escapeHtml(method)}</span>`;
        } else if (mLower.includes('rocket')) {
          methodBadge = `<span class="account-badge rocket"><i class="fa-solid fa-bolt"></i> ${escapeHtml(method)}</span>`;
        } else if (mLower.includes('bank')) {
          methodBadge = `<span class="account-badge bank"><i class="fa-solid fa-building-columns"></i> ${escapeHtml(method)}</span>`;
        }

        let typeBadge = (type === 'deposit')
          ? `<span class="entry-type-badge type-in"><i class="fa-solid fa-circle-down"></i> Inflow</span>`
          : `<span class="entry-type-badge type-out"><i class="fa-solid fa-circle-up"></i> Outflow</span>`;

        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td class="text-center" style="color: var(--text-dim); font-size: 0.78rem;">${idx + 1}</td>
          <td style="white-space: nowrap; font-size: 0.82rem; color: var(--text-table-head);">
            <i class="fa-regular fa-calendar" style="color: var(--text-dim); margin-right: 4px;"></i>
            ${formatDateDisplay(r.date)}
          </td>
          <td>${getPartnerBadge(r.partner)}</td>
          <td class="text-center">${typeBadge}</td>
          <td>${methodBadge}</td>
          <td>
            <div style="font-weight: 600; color: var(--text-main);">${escapeHtml(r.description || '-')}</div>
          </td>
          <td class="text-right amount-val" style="color: var(--accent-green); font-weight: 700;">
            ${type === 'deposit' ? `৳ ${formatBDT(amt)}` : '-'}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-red); font-weight: 700;">
            ${type === 'expense' ? `৳ ${formatBDT(amt)}` : '-'}
          </td>
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              <button class="action-btn" onclick="openPartnerEditModal(${r.id})" title="Edit">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deletePartnerRecord(${r.id})" title="Delete">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function openPartnerModal(defaultType = 'deposit') {
      document.getElementById('partner-fund-form').reset();
      document.getElementById('partner-form-id').value = '';

      if (defaultType === 'expense') {
        document.getElementById('partner-type-exp').checked = true;
        document.getElementById('partner-form-amount').value = '';
        document.getElementById('partner-form-desc').value = '';
        document.getElementById('partner-form-name').value = 'Shared Fund';
        document.getElementById('partner-form-date').value = new Date().toISOString().split('T')[0];
      } else {
        document.getElementById('partner-type-dep').checked = true;
        document.getElementById('partner-form-amount').value = '250';
        document.getElementById('partner-form-desc').value = 'Friday ৳250 weekly deposit';
        document.getElementById('partner-form-name').value = 'Ifty';
        populateFridayOptions();
      }

      updatePartnerModalTheme();
      document.getElementById('partner-fund-modal').classList.add('active');
    }

    function openQuickPartnerDeposit(partnerName) {
      openPartnerModal('deposit');
      document.getElementById('partner-form-name').value = partnerName;
      document.getElementById('partner-form-desc').value = `${partnerName} - Friday ৳250 weekly deposit`;
    }

    function closePartnerModal() {
      document.getElementById('partner-fund-modal').classList.remove('active');
    }

    function updatePartnerModalTheme() {
      const isExp = document.getElementById('partner-type-exp').checked;
      const saveBtn = document.getElementById('partner-save-btn');
      const amtInput = document.getElementById('partner-form-amount');
      const dateLabel = document.getElementById('partner-date-label');
      const fridaySelect = document.getElementById('partner-form-friday-select');
      const standardDate = document.getElementById('partner-form-date');

      if (isExp) {
        dateLabel.innerHTML = 'Expense Date <span class="req">*</span>';
        if (fridaySelect) fridaySelect.style.display = 'none';
        if (standardDate) {
          standardDate.style.display = 'block';
          if (!standardDate.value) standardDate.value = new Date().toISOString().split('T')[0];
        }
        saveBtn.className = 'btn btn-outline';
        saveBtn.style.borderColor = 'rgba(239, 68, 68, 0.6)';
        saveBtn.style.color = 'var(--accent-red)';
        saveBtn.innerHTML = '<i class="fa-solid fa-arrow-up-from-bracket"></i> <span>Save Fund Expense</span>';
        amtInput.style.color = 'var(--accent-red)';
      } else {
        dateLabel.innerHTML = 'Friday Deposit Date <span class="req">*</span>';
        if (fridaySelect) {
          fridaySelect.style.display = 'block';
          if (!fridaySelect.value) populateFridayOptions();
        }
        if (standardDate) standardDate.style.display = 'none';
        saveBtn.className = 'btn btn-success';
        saveBtn.style.borderColor = '';
        saveBtn.style.color = '#ffffff';
        saveBtn.innerHTML = '<i class="fa-solid fa-floppy-disk"></i> <span>Save Deposit</span>';
        amtInput.style.color = 'var(--accent-green)';
      }
    }

    function openPartnerEditModal(id) {
      const rec = allPartnerRecords.find(r => Number(r.id) === Number(id));
      if (!rec) return;

      document.getElementById('partner-form-id').value = rec.id;
      document.getElementById('partner-form-name').value = rec.partner || 'Ifty';
      document.getElementById('partner-form-method').value = rec.method || 'bKash';
      document.getElementById('partner-form-amount').value = rec.amount || 250;
      document.getElementById('partner-form-desc').value = rec.description || '';

      if (rec.type === 'expense') {
        document.getElementById('partner-type-exp').checked = true;
        document.getElementById('partner-form-date').value = rec.date || new Date().toISOString().split('T')[0];
      } else {
        document.getElementById('partner-type-dep').checked = true;
        populateFridayOptions(rec.date);
      }

      updatePartnerModalTheme();
      document.getElementById('partner-fund-modal').classList.add('active');
    }

    async function handlePartnerFormSubmit(e) {
      e.preventDefault();
      const idVal = document.getElementById('partner-form-id').value;
      const isExp = document.getElementById('partner-type-exp').checked;
      const type = isExp ? 'expense' : 'deposit';
      const partner = document.getElementById('partner-form-name').value;
      const method = document.getElementById('partner-form-method').value;
      const amount = parseFloat(document.getElementById('partner-form-amount').value || 0);
      const date = isExp
        ? document.getElementById('partner-form-date').value
        : document.getElementById('partner-form-friday-select').value;
      const description = document.getElementById('partner-form-desc').value.trim();

      const recordObj = {
        id: idVal ? Number(idVal) : Date.now(),
        type,
        partner,
        method,
        amount,
        date,
        description,
        created_at: new Date().toISOString()
      };

      await savePartnerRecord(recordObj);
      closePartnerModal();
    }

    async function savePartnerRecord(data) {
      if (!data.id) data.id = Date.now();
      data.amount = parseFloat(data.amount || 0);

      // 1. Firebase Cloud Sync
      if (rtdb) {
        try {
          await rtdb.ref('partner_fund/' + data.id).set(data);
        } catch (err) {
          console.warn('Firebase partner fund save error:', err);
        }
      }

      // 2. Local memory update
      const idx = allPartnerRecords.findIndex(r => Number(r.id) === Number(data.id));
      if (idx !== -1) {
        allPartnerRecords[idx] = data;
      } else {
        allPartnerRecords.unshift(data);
      }
      savePartnerToLocalStorage(allPartnerRecords);
      updatePartnerUI();

      const typeLabel = (data.type === 'deposit') ? 'Deposit' : 'Expense';
      showToast(`✅ ${data.partner}: ৳${formatBDT(data.amount)} (${data.method}) ${typeLabel} saved!`);
      return true;
    }

    async function deletePartnerRecord(id) {
      const targetId = Number(id);
      const rec = allPartnerRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      if (!confirm(`Are you sure you want to delete ${rec.partner}'s ৳${formatBDT(rec.amount)} entry?`)) {
        return;
      }

      if (rtdb) {
        try {
          await rtdb.ref('partner_fund/' + targetId).remove();
        } catch (err) {
          console.warn('Firebase partner delete error:', err);
        }
      }

      allPartnerRecords = allPartnerRecords.filter(r => Number(r.id) !== targetId);
      savePartnerToLocalStorage(allPartnerRecords);
      updatePartnerUI();
      showToast('🗑️ Partner fund entry deleted');
    }

    // WhatsApp Reminder Send Functions
    function sendPartnerWhatsAppReminder(partnerName) {
      let rawPhone = partnerPhoneNumbers[partnerName] || '';
      let phone = rawPhone.replace(/[^0-9]/g, '');

      if (!phone) {
        showToast(`⚠️ WhatsApp number not set for ${partnerName}. Please add a number.`);
        openPartnerPhonesModal();
        return;
      }

      // Format Bangladeshi phone number (8801...)
      if (phone.startsWith('0')) {
        phone = '88' + phone;
      } else if (!phone.startsWith('880')) {
        phone = '880' + phone;
      }

      const activeFri = getActiveFridayDate();
      const friDisplay = formatFridayEnglish(activeFri);

      const msg = 
`Assalamu Alaikum ${partnerName},
Friendly reminder: tomorrow (${friDisplay}) is our weekly ৳250 Offside Exports Partners Fund contribution date.

Payment Channels:
• bKash: 01834093932 (Personal)
• Rocket: 018927170930
• Or Cash in hand

Please send your deposit and confirm in the Partners Fund ledger or group chat. Thank you!
— Offside Exports (ESTD 2026)`;

      const waUrl = `https://wa.me/${phone}?text=${encodeURIComponent(msg)}`;
      window.open(waUrl, '_blank');
      showToast(`💬 Opened WhatsApp reminder for ${partnerName}`);
    }

    function sendAllDueWhatsAppReminders() {
      const activeFri = getActiveFridayDate();
      const duePartners = [];

      ['Ifty', 'Ratul', 'Hasib', 'Tanjir'].forEach(name => {
        const hasPaid = allPartnerRecords.some(r => 
          r.type === 'deposit' && 
          r.partner === name && 
          r.date === activeFri
        );
        if (!hasPaid) {
          duePartners.push(name);
        }
      });

      if (duePartners.length === 0) {
        showToast('🎉 All 4 partners have completed their ৳250 deposit for this Friday!');
        return;
      }

      const namesList = duePartners.join(', ');
      const proceed = confirm(`Pending ৳250 Friday deposits from: ${namesList}\n\nSend WhatsApp reminders now?`);
      if (!proceed) return;

      duePartners.forEach((pName, idx) => {
        setTimeout(() => {
          sendPartnerWhatsAppReminder(pName);
        }, idx * 800);
      });
    }

    function exportPartnerFundCSV() {
      if (allPartnerRecords.length === 0) {
        alert('No partner fund entries available to export.');
        return;
      }

      let csv = '﻿SL,Date,Partner,Type,Payment Method,Description,Deposit (BDT),Expense (BDT)\r\n';

      allPartnerRecords.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'deposit';
        const inAmt = (type === 'deposit') ? amt : 0;
        const outAmt = (type === 'expense') ? amt : 0;
        csv += `${idx + 1},"${r.date || ''}","${r.partner || ''}","${type === 'deposit' ? 'Deposit' : 'Expense'}","${r.method || ''}","${(r.description || '').replace(/"/g, '""')}",${inAmt},${outAmt}\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_4_Partners_Fund_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 Partner Fund CSV downloaded');
    }


    // Master persist function: updates allRecords, saves to LocalStorage, syncs to IndexedDB
    function persistRecords(updatedRecords) {
      allRecords = updatedRecords;
      saveToLocalStorage(allRecords);
      syncToIndexedDB(allRecords);
      refreshUI();
    }

    // IndexedDB backup sync
    function initIndexedDB() {
      return new Promise((resolve) => {
        try {
          const req = indexedDB.open("OffsideExportsDB_v4", 1);
          req.onupgradeneeded = (e) => {
            const db = e.target.result;
            if (!db.objectStoreNames.contains("records")) {
              db.createObjectStore("records", { keyPath: "id" });
            }
          };
          req.onsuccess = (e) => {
            dbInstance = e.target.result;
            resolve(dbInstance);
          };
          req.onerror = () => {
            resolve(null);
          };
        } catch (e) {
          resolve(null);
        }
      });
    }

    function syncToIndexedDB(records) {
      if (!dbInstance) return;
      try {
        const tx = dbInstance.transaction("records", "readwrite");
        const store = tx.objectStore("records");
        store.clear();
        records.forEach(r => store.put(r));
      } catch (e) {
        console.warn("IndexedDB sync error:", e);
      }
    }

    function loadFromIndexedDB() {
      return new Promise((resolve) => {
        if (!dbInstance) {
          resolve(null);
          return;
        }
        try {
          const tx = dbInstance.transaction("records", "readonly");
          const store = tx.objectStore("records");
          const req = store.getAll();
          req.onsuccess = () => {
            resolve(req.result || null);
          };
          req.onerror = () => {
            resolve(null);
          };
        } catch (e) {
          resolve(null);
        }
      });
    }

    // XAMPP MySQL API base URL
    const XAMPP_API = "http://localhost/offside-exports/api.php";

    async function tryFetch(url, options = {}) {
      try {
        const res = await fetch(url, { ...options, signal: AbortSignal.timeout(3000) });
        if (!res.ok) return null;
        return await res.json();
      } catch (e) {
        return null;
      }
    }

    async function initStorageEngine() {
      if (!activeUnlockedUid) return;
      updateDBStatusPill("checking");

      // 1. Primary: Firebase Cloud Realtime Database (instant real-time sync across all devices)
      if (rtdb) {
        try {
          // Listen to connection status
          rtdb.ref(".info/connected").on("value", (snap) => {
            if (snap.val() === true) {
              isCloudSynced = true;
              updateDBStatusPill("cloud");
            } else if (!isCloudSynced) {
              updateDBStatusPill("checking");
            }
          });

          // Listen to real-time changes
          rtdb.ref("records").on("value", (snapshot) => {
            const data = snapshot.val();
            let recordsList = [];
            if (data) {
              if (Array.isArray(data)) {
                recordsList = data.filter(item => item != null);
              } else if (typeof data === "object") {
                recordsList = Object.values(data);
              }
              // Sort descending by id
              recordsList.sort((a, b) => Number(b.id || 0) - Number(a.id || 0));
            }
            allRecords = recordsList;
            saveToLocalStorage(allRecords);
            syncToIndexedDB(allRecords);
            isCloudSynced = true;
            updateDBStatusPill("cloud");
            refreshUI();
          }, (err) => {
            console.warn("Firebase realtime error:", err);
            if (isPermissionError(err)) {
              handleRealtimePermissionError(err);
              return;
            }
            fallbackStorage();
          });

          // Also check local XAMPP in background
          tryFetch(`${XAMPP_API}?action=records`).then(apiData => {
            if (apiData && apiData.success) {
              isServerApiAvailable = true;
            }
          });

          return;
        } catch (err) {
          console.warn("Firebase connection error, falling back:", err);
        }
      }

      fallbackStorage();
    }

    async function fallbackStorage() {
      // 2. Try XAMPP MySQL API
      const apiData = await tryFetch(`${XAMPP_API}?action=records`);
      if (apiData && apiData.success && Array.isArray(apiData.records)) {
        isServerApiAvailable = true;
        allRecords = apiData.records;
        saveToLocalStorage(allRecords);
        syncToIndexedDB(allRecords);
        updateDBStatusPill("mysql");
        refreshUI();
        return;
      }

      // 3. Fall back: LocalStorage permanent cache
      const localData = loadFromLocalStorage();
      if (localData !== null && Array.isArray(localData)) {
        allRecords = localData;
        await initIndexedDB();
        syncToIndexedDB(allRecords);
        updateDBStatusPill("local");
        refreshUI();
        return;
      }

      // 4. Fall back: IndexedDB
      await initIndexedDB();
      const idbData = await loadFromIndexedDB();
      if (idbData !== null && Array.isArray(idbData) && idbData.length > 0) {
        allRecords = idbData;
        saveToLocalStorage(allRecords);
        updateDBStatusPill("local");
        refreshUI();
        return;
      }

      allRecords = JSON.parse(JSON.stringify(DEFAULT_SEED_DATA));
      saveToLocalStorage(allRecords);
      syncToIndexedDB(allRecords);
      updateDBStatusPill("local");
      refreshUI();
    }

    function updateDBStatusPill(state) {
      const pill = document.getElementById("db-status-indicator");
      const text = document.getElementById("db-status-text");
      if (!pill || !text) return;
      if (state === "cloud") {
        pill.style.borderColor = "rgba(16, 185, 129, 0.5)";
        pill.style.background = "rgba(16, 185, 129, 0.15)";
        text.innerHTML = '<strong style="color: var(--accent-green);"><i class="fa-solid fa-cloud"></i> Cloud Live Connected</strong> (Real-time Sync)';
      } else if (state === "mysql") {
        pill.style.borderColor = "rgba(16, 185, 129, 0.5)";
        pill.style.background = "rgba(16, 185, 129, 0.15)";
        text.innerHTML = '<strong style="color: var(--accent-green);"><i class="fa-solid fa-database"></i> MySQL Connected</strong> (XAMPP Storage)';
      } else if (state === "checking") {
        pill.style.borderColor = "rgba(245, 158, 11, 0.4)";
        pill.style.background = "rgba(245, 158, 11, 0.1)";
        text.innerHTML = '<strong style="color: var(--accent-amber);"><i class="fa-solid fa-spinner fa-spin"></i> Connecting Cloud...</strong>';
      } else {
        pill.style.borderColor = "rgba(56, 189, 248, 0.4)";
        pill.style.background = "rgba(56, 189, 248, 0.1)";
        text.innerHTML = '<strong style="color: var(--accent-cyan);"><i class="fa-solid fa-hard-drive"></i> Offline Cache Active</strong>';
      }
    }

    // ==========================================================================
    // CRUD OPERATIONS (SAVE, EDIT, DELETE, PAY) WITH INSTANT CLOUD BROADCAST
    // ==========================================================================
    async function saveRecord(recordData) {
      const isEdit = Boolean(recordData.id);

      const bill = parseFloat(recordData.total_bill || 0);
      const rcvd = parseFloat(recordData.amount_received || 0);
      recordData.total_bill = bill;
      recordData.amount_received = rcvd;
      recordData.receivable_due = bill - rcvd;
      recordData.status = computeStatus(bill, rcvd);

      if (!recordData.id) {
        // Timestamp-based collision-proof unique ID
        recordData.id = Date.now();
      } else {
        recordData.id = Number(recordData.id);
      }

      // 1. Firebase Cloud Realtime Database (broadcasts to all open phones and laptops)
      if (rtdb) {
        try {
          await rtdb.ref("records/" + recordData.id).set(recordData);
          showToast(isEdit ? "✅ Record updated in cloud!" : "✅ New customer saved to cloud!");
        } catch (err) {
          console.warn("Firebase save error:", err);
        }
      }

      // 2. Local XAMPP MySQL sync if available
      if (isServerApiAvailable) {
        try {
          const action = isEdit ? "update" : "add";
          const url = `${XAMPP_API}?action=${action}${isEdit ? "&id=" + recordData.id : ""}`;
          await fetch(url, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(recordData)
          });
        } catch (err) {
          console.warn("MySQL save sync error:", err);
        }
      }

      // 3. Local memory & storage fallback
      let updated = [...allRecords];
      const targetId = Number(recordData.id);
      const idx = updated.findIndex(r => Number(r.id) === targetId);
      if (idx !== -1) {
        updated[idx] = { ...updated[idx], ...recordData };
      } else {
        updated.unshift(recordData);
      }
      persistRecords(updated);

      if (!rtdb) {
        showToast(isEdit ? "✅ Record updated!" : "✅ New customer saved!");
      }
      return true;
    }

    async function deleteRecord(id) {
      const targetId = Number(id);
      const rec = allRecords.find(r => Number(r.id) === targetId);
      const name = rec ? rec.client_name : "this customer";
      if (!confirm(`Are you sure you want to delete "${name}"'s record?`)) {
        return;
      }

      // 1. Delete from Firebase Cloud (instant broadcast to all devices)
      if (rtdb) {
        try {
          await rtdb.ref("records/" + targetId).remove();
        } catch (err) {
          console.warn("Firebase delete error:", err);
        }
      }

      // 2. Delete from XAMPP MySQL
      if (isServerApiAvailable) {
        try {
          await fetch(`${XAMPP_API}?action=delete&id=${targetId}`, { method: "POST" });
        } catch (err) {
          console.warn("MySQL delete error:", err);
        }
      }

      const updated = allRecords.filter(r => Number(r.id) !== targetId);
      persistRecords(updated);
      showToast("🗑️ Customer record permanently deleted from cloud");
    }

    async function addIncrementalPayment(id, amount, method, notes) {
      const targetId = Number(id);
      const rec = allRecords.find(r => Number(r.id) === targetId);
      if (!rec) return false;

      const prevRcvd = parseFloat(rec.amount_received || 0);
      const addAmt = parseFloat(amount || 0);
      const payHist = Array.isArray(rec.payment_history) && rec.payment_history.length > 0
        ? rec.payment_history.slice()
        : (prevRcvd > 0 ? [{ amount: prevRcvd, date: rec.date || getBDTodayISO(), method: rec.payment_method || '' }] : []);
      payHist.push({
        amount: addAmt,
        date: typeof getBDTodayISO === 'function' ? getBDTodayISO() : new Date().toISOString().slice(0, 10),
        method: method || rec.payment_method || ''
      });

      const newReceived = prevRcvd + addAmt;
      const newDue = parseFloat(rec.total_bill || 0) - newReceived;
      rec.amount_received = newReceived;
      rec.payment_history = payHist;
      rec.receivable_due = newDue;
      rec.payment_method = method || rec.payment_method;
      rec.status = computeStatus(rec.total_bill, newReceived);
      if (typeof logActivity === 'function') {
        logActivity('Payment', rec.client_name, `Received ৳ ${formatBDT(addAmt)} (${payHist.map(p => formatBDT(typeof p === 'object' ? p.amount : p)).join(' + ')} = ৳ ${formatBDT(newReceived)})`);
      }
      if (notes) {
        rec.notes = rec.notes ? `${rec.notes} | [৳${amount} via ${method}: ${notes}]` : `[৳${amount} via ${method}: ${notes}]`;
      }

      // 1. Update Firebase Cloud (broadcasts to all open phones and laptops)
      if (rtdb) {
        try {
          await rtdb.ref("records/" + targetId).set(rec);
          // Log payment transaction
          rtdb.ref("payments/" + targetId).push({
            amount: parseFloat(amount),
            payment_method: method,
            notes: notes,
            date: new Date().toISOString()
          });
        } catch (err) {
          console.warn("Firebase payment sync error:", err);
        }
      }

      // 2. Update XAMPP MySQL
      if (isServerApiAvailable) {
        try {
          await fetch(`${XAMPP_API}?action=pay&id=${targetId}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              amount: amount,
              payment_method: method,
              notes: notes,
              date: new Date().toISOString().split("T")[0]
            })
          });
        } catch (err) {
          console.warn("MySQL pay error:", err);
        }
      }

      persistRecords(allRecords);
      showToast(`✅ Payment of ৳${amount} recorded and synced to cloud!`);
      return true;
    }

    async function clearAllRecords() {
      if (confirm("⚠️ Are you sure you want to permanently clear ALL customer ledger records from the cloud database?")) {
        if (rtdb) {
          try {
            await rtdb.ref("records").remove();
          } catch(e) {}
        }
        if (isServerApiAvailable) {
          try {
            await fetch(`${XAMPP_API}?action=clear_all`, { method: "POST" });
          } catch(e) {}
        }
        persistRecords([]);
        closeBackupModal();
        showToast("🗑️ All customer records cleared");
      }
    }

    function refreshUI() {
      updateKPICards();
      renderTable();
    }

    function updateKPICards() {
      let totalBill = 0;
      let totalReceived = 0;
      let totalDue = 0;
      let paidCount = 0;
      let partialCount = 0;
      let dueCount = 0;

      allRecords.forEach(r => {
        const bill = parseFloat(r.total_bill || 0);
        const rcvd = parseFloat(r.amount_received || 0);
        const due = parseFloat(r.receivable_due || (bill - rcvd));

        totalBill += bill;
        totalReceived += rcvd;
        totalDue += due;

        const status = r.status || computeStatus(bill, rcvd);
        if (status === 'paid') paidCount++;
        else if (status === 'partial') partialCount++;
        else dueCount++;
      });

      document.getElementById('kpi-total-bill').textContent = formatBDT(totalBill);
      document.getElementById('kpi-total-received').textContent = formatBDT(totalReceived);
      document.getElementById('kpi-total-due').textContent = formatBDT(totalDue);
      document.getElementById('kpi-total-clients').textContent = allRecords.length;

      document.getElementById('kpi-paid-count').textContent = paidCount;
      document.getElementById('kpi-partial-count').textContent = partialCount;
      document.getElementById('kpi-due-count').textContent = dueCount;

      const rate = totalBill > 0 ? ((totalReceived / totalBill) * 100).toFixed(1) : 0;
      document.getElementById('kpi-collection-rate').textContent = `${rate}%`;
      document.getElementById('kpi-progress-bar').style.width = `${Math.min(rate, 100)}%`;

      const elNavCust = document.getElementById('nav-badge-customer-count');
      if (elNavCust) elNavCust.textContent = `${allRecords.length} Clients`;

      // Filter tabs counts
      document.getElementById('filter-count-all').textContent = allRecords.length;
      document.getElementById('filter-count-due').textContent = dueCount;
      document.getElementById('filter-count-partial').textContent = partialCount;
      document.getElementById('filter-count-paid').textContent = paidCount;
    }

    function renderTable() {
      const tbody = document.getElementById('ledger-table-body');
      const emptyState = document.getElementById('table-empty-placeholder');
      tbody.innerHTML = '';

      const query = (document.getElementById('table-search-input').value || '').trim().toLowerCase();
      const methodFilter = document.getElementById('method-filter-select').value;
      const sortVal = document.getElementById('sort-select').value;

      // Filter
      let filtered = allRecords.filter(r => {
        const bill = parseFloat(r.total_bill || 0);
        const rcvd = parseFloat(r.amount_received || 0);
        const status = r.status || computeStatus(bill, rcvd);

        // Status filter
        if (currentFilterStatus !== 'all' && status !== currentFilterStatus) {
          return false;
        }

        // Method filter
        if (methodFilter !== 'all') {
          if (methodFilter === 'none') {
            if (r.payment_method) return false;
          } else {
            if (!r.payment_method || !r.payment_method.toLowerCase().includes(methodFilter.toLowerCase())) {
              return false;
            }
          }
        }

        // Query search
        if (query) {
          const matchName = (r.client_name || '').toLowerCase().includes(query);
          const matchInv = (r.invoice_no || '').toLowerCase().includes(query);
          const matchPhone = (r.phone || '').toLowerCase().includes(query);
          const matchNotes = (r.notes || '').toLowerCase().includes(query);
          if (!matchName && !matchInv && !matchPhone && !matchNotes) return false;
        }

        return true;
      });

      // Sort
      filtered.sort((a, b) => {
        if (sortVal === 'date-desc') return new Date(b.date || 0) - new Date(a.date || 0);
        if (sortVal === 'date-asc') return new Date(a.date || 0) - new Date(b.date || 0);
        if (sortVal === 'due-desc') return parseFloat(b.receivable_due || 0) - parseFloat(a.receivable_due || 0);
        if (sortVal === 'bill-desc') return parseFloat(b.total_bill || 0) - parseFloat(a.total_bill || 0);
        if (sortVal === 'name-asc') return (a.client_name || '').localeCompare(b.client_name || '');
        return 0;
      });

      if (filtered.length === 0) {
        emptyState.style.display = 'block';
        return;
      }
      emptyState.style.display = 'none';

      filtered.forEach((r, idx) => {
        const bill = parseFloat(r.total_bill || 0);
        const rcvd = parseFloat(r.amount_received || 0);
        const due = parseFloat(r.receivable_due != null ? r.receivable_due : (bill - rcvd));
        const status = r.status || computeStatus(bill, rcvd);

        let statusBadge = '';
        if (status === 'paid') {
          statusBadge = '<span class="badge-status paid"><i class="fa-solid fa-circle-check"></i> Paid</span>';
        } else if (status === 'partial') {
          statusBadge = '<span class="badge-status partial"><i class="fa-solid fa-circle-half-stroke"></i> Partial</span>';
        } else {
          statusBadge = '<span class="badge-status due"><i class="fa-solid fa-circle-xmark"></i> Due</span>';
        }

        // Payment method badge
        let methodBadge = '<span style="color: var(--text-dim);">-</span>';
        if (r.payment_method) {
          const mLower = r.payment_method.toLowerCase();
          if (mLower.includes('bkash')) {
            methodBadge = `<span class="pay-badge bkash"><i class="fa-solid fa-mobile-screen"></i> ${r.payment_method}</span>`;
          } else if (mLower.includes('rocket')) {
            methodBadge = `<span class="pay-badge rocket"><i class="fa-solid fa-bolt"></i> ${r.payment_method}</span>`;
          } else if (mLower.includes('cash')) {
            methodBadge = `<span class="pay-badge cash"><i class="fa-solid fa-money-bill-wave"></i> ${r.payment_method}</span>`;
          } else {
            methodBadge = `<span class="pay-badge nagad">${r.payment_method}</span>`;
          }
        }

        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td class="text-center" style="color: var(--text-dim); font-size: 0.78rem;">${idx + 1}</td>
          <td style="white-space: nowrap; font-size: 0.82rem; color: var(--text-table-head);">
            <i class="fa-regular fa-calendar" style="color: var(--text-dim); margin-right: 4px;"></i>
            ${formatDateDisplay(r.date)}
          </td>
          <td>
            <div class="client-cell">
              <span>${escapeHtml(r.client_name)}</span>
              ${r.phone ? `<span class="client-sub"><i class="fa-solid fa-phone" style="font-size: 0.65rem;"></i> ${r.phone}</span>` : ''}
            </div>
          </td>
          <td style="font-family: 'Outfit', sans-serif; font-size: 0.82rem; color: var(--text-muted);">
            ${r.invoice_no ? escapeHtml(r.invoice_no) : '-'}
          </td>
          <td class="text-right amount-val">
            <div>৳ ${formatBDT(bill)}</div>
            ${Array.isArray(r.bill_history) && r.bill_history.length > 1 ? `<div style="display:flex;flex-wrap:wrap;justify-content:flex-end;align-items:center;gap:3px;font-size:0.7rem;color:var(--text-muted);font-weight:500;margin-top:3px;">${r.bill_history.map((v, i) => `<button type="button" onclick="editBillHistoryItem(${r.id}, ${i})" title="Click to edit or remove this sale entry" style="background:var(--bg-input);border:1px solid var(--border-subtle);color:var(--text-main);border-radius:6px;padding:1px 6px;font-size:0.68rem;cursor:pointer;display:inline-flex;align-items:center;gap:3px;">${formatBDT(v)} <i class="fa-solid fa-pen" style="font-size:0.55rem;opacity:0.65;"></i></button>`).join('<span>+</span>')}</div>` : ''}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-green);">
            <div>${rcvd > 0 ? `৳ ${formatBDT(rcvd)}` : '-'}</div>
            ${Array.isArray(r.payment_history) && r.payment_history.length > 1 ? `<div style="display:flex;flex-wrap:wrap;justify-content:flex-end;align-items:center;gap:3px;font-size:0.7rem;color:var(--text-muted);font-weight:500;margin-top:3px;">${r.payment_history.map((p, i) => {
              const amt = typeof p === 'object' && p !== null ? parseFloat(p.amount || 0) : parseFloat(p || 0);
              const meta = typeof p === 'object' && p !== null ? [p.date ? formatDateDisplay(p.date) : '', p.method || ''].filter(Boolean).join(' • ') : '';
              return `<button type="button" onclick="editPaymentHistoryItem(${r.id}, ${i})" title="${escapeHtml(meta ? meta + ' — Click to edit' : 'Click to edit or remove')}" style="background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.28);color:var(--accent-green);border-radius:6px;padding:1px 6px;font-size:0.68rem;cursor:pointer;display:inline-flex;align-items:center;gap:3px;">${formatBDT(amt)} <i class="fa-solid fa-pen" style="font-size:0.55rem;opacity:0.7;"></i></button>`;
            }).join('<span>+</span>')}<span>= ${formatBDT(rcvd)}</span></div>` : ''}
          </td>
          <td class="text-right">
            <span class="amount-due-highlight ${due <= 0 ? 'cleared' : ''}">
              ${due <= 0 ? '৳ 0 (Paid)' : `৳ ${formatBDT(due)}`}
            </span>
          </td>
          <td>${methodBadge}</td>
          <td style="font-size: 0.8rem; color: var(--text-muted);">${r.expected_date ? formatDateDisplay(r.expected_date) : '-'}</td>
          <td class="text-center">${statusBadge}</td>
          <td style="max-width: 160px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 0.8rem; color: var(--text-muted);" title="${escapeHtml(r.notes || '')}">
            ${r.notes ? escapeHtml(r.notes) : '-'}
          </td>
          <td>
            <div class="row-actions">
              <button class="action-btn" style="color:var(--accent-blue,#38bdf8);" onclick="quickAddSale(${r.id})" title="Add New Sale to Total Bill">
                <i class="fa-solid fa-cart-plus"></i>
              </button>
              <button class="action-btn pay" onclick="openQuickPayModal(${r.id})" title="Receive Payment">
                <i class="fa-solid fa-plus"></i>
              </button>
              <button class="action-btn" onclick="openReceiptModal(${r.id})" title="View & Print Receipt">
                <i class="fa-solid fa-receipt"></i>
              </button>
              <button class="action-btn wa" onclick="sendWhatsAppReminder(${r.id})" title="Send WhatsApp Statement">
                <i class="fa-brands fa-whatsapp"></i>
              </button>
              <button class="action-btn" onclick="openEditModal(${r.id})" title="Edit Record">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteRecord(${r.id})" title="Delete Record">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    
    function formatDateDisplay(dStr) {
      if (!dStr) return '-';
      try {
        const parts = dStr.split('-');
        if (parts.length === 3) {
          const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
          const monthIdx = parseInt(parts[1], 10) - 1;
          return `${parts[2]}-${months[monthIdx] || parts[1]}-${parts[0]}`;
        }
      } catch (e) {}
      return dStr;
    }

    function escapeHtml(text) {
      if (!text) return '';
      return String(text).replace(/[&<>"']/g, function(m) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' }[m];
      });
    }

    function setStatusFilter(status, btnElement) {
      currentFilterStatus = status;
      document.querySelectorAll('.filter-pill').forEach(b => b.classList.remove('active'));
      if (btnElement) btnElement.classList.add('active');
      renderTable();
    }

    function filterRecords() {
      renderTable();
    }

    // ==========================================================================
    // MODAL HANDLERS
    // ==========================================================================
    function openAddModal() {
      document.getElementById('record-form').reset();
      document.getElementById('form-record-id').value = '';
      document.getElementById('record-modal-title').innerHTML = `
        <i class="fa-solid fa-user-plus" style="color: var(--blue-glow);"></i>
        <span>Add New Customer Record</span>
      `;
      // Auto-set today date
      const today = new Date().toISOString().split('T')[0];
      document.getElementById('form-date').value = today;

      // Auto generate next invoice no
      const count = allRecords.length + 1;
      const invNum = `INV-${String(count).padStart(3, '0')}`;
      document.getElementById('form-invoice-no').value = invNum;

      calculateModalDue();
      document.getElementById('record-modal').classList.add('active');
    }

    function openEditModal(id) {
      const rec = allRecords.find(r => r.id === id);
      if (!rec) return;

      document.getElementById('form-record-id').value = rec.id;
      document.getElementById('form-client-name').value = rec.client_name || '';
      document.getElementById('form-phone').value = rec.phone || '';
      document.getElementById('form-invoice-no').value = rec.invoice_no || '';
      document.getElementById('form-date').value = rec.date || '';
      document.getElementById('form-total-bill').value = rec.total_bill || 0;
      document.getElementById('form-amount-received').value = rec.amount_received || 0;
      document.getElementById('form-payment-method').value = rec.payment_method || '';
      document.getElementById('form-expected-date').value = rec.expected_date || '';
      document.getElementById('form-notes').value = rec.notes || '';

      document.getElementById('record-modal-title').innerHTML = `
        <i class="fa-solid fa-user-pen" style="color: var(--blue-glow);"></i>
        <span>Edit Customer Record</span>
      `;

      calculateModalDue();
      document.getElementById('record-modal').classList.add('active');
    }

    function closeRecordModal() {
      document.getElementById('record-modal').classList.remove('active');
    }

    function calculateModalDue() {
      const bill = parseFloat(document.getElementById('form-total-bill').value || 0);
      const rcvd = parseFloat(document.getElementById('form-amount-received').value || 0);
      const due = bill - rcvd;

      document.getElementById('calc-preview-bill').textContent = `৳ ${formatBDT(bill)}`;
      document.getElementById('calc-preview-received').textContent = `৳ ${formatBDT(rcvd)}`;
      document.getElementById('calc-preview-due').textContent = `৳ ${formatBDT(due)}`;

      const dueElem = document.getElementById('calc-preview-due');
      if (due <= 0) {
        dueElem.style.color = 'var(--accent-green)';
      } else {
        dueElem.style.color = 'var(--accent-red)';
      }
    }

    async function handleRecordFormSubmit(e) {
      e.preventDefault();
      const idVal = document.getElementById('form-record-id').value;
      const clientName = document.getElementById('form-client-name').value.trim();
      const phone = document.getElementById('form-phone').value.trim();
      const invoiceNo = document.getElementById('form-invoice-no').value.trim();
      const date = document.getElementById('form-date').value;
      const totalBill = parseFloat(document.getElementById('form-total-bill').value || 0);
      const amountReceived = parseFloat(document.getElementById('form-amount-received').value || 0);
      const paymentMethod = document.getElementById('form-payment-method').value;
      const expectedDate = document.getElementById('form-expected-date').value;
      const notes = document.getElementById('form-notes').value.trim();
      const receivableDue = totalBill - amountReceived;
      const status = computeStatus(totalBill, amountReceived);

      let billHistory = [totalBill];
      let paymentHistory = amountReceived > 0 ? [{ amount: amountReceived, date, method: paymentMethod }] : [];
      if (idVal) {
        const existingRec = allRecords.find(r => r.id === parseInt(idVal, 10));
        if (existingRec) {
          const prevBill = parseFloat(existingRec.total_bill || 0);
          const prevHist = Array.isArray(existingRec.bill_history) && existingRec.bill_history.length > 0
            ? existingRec.bill_history.slice()
            : (prevBill > 0 ? [prevBill] : []);
          if (totalBill > prevBill) {
            prevHist.push(totalBill - prevBill);
          } else if (totalBill !== prevBill) {
            prevHist.splice(0, prevHist.length, totalBill);
          }
          billHistory = prevHist;

          const prevRcvd = parseFloat(existingRec.amount_received || 0);
          const prevPayHist = Array.isArray(existingRec.payment_history) && existingRec.payment_history.length > 0
            ? existingRec.payment_history.slice()
            : (prevRcvd > 0 ? [{ amount: prevRcvd, date: existingRec.date || date, method: existingRec.payment_method || paymentMethod }] : []);
          if (amountReceived > prevRcvd) {
            prevPayHist.push({ amount: amountReceived - prevRcvd, date: typeof getBDTodayISO === 'function' ? getBDTodayISO() : date, method: paymentMethod });
          } else if (amountReceived !== prevRcvd) {
            prevPayHist.splice(0, prevPayHist.length, ...(amountReceived > 0 ? [{ amount: amountReceived, date, method: paymentMethod }] : []));
          }
          paymentHistory = prevPayHist;
        }
      }

      const recordObj = {
        date,
        client_name: clientName,
        invoice_no: invoiceNo,
        total_bill: totalBill,
        bill_history: billHistory,
        amount_received: amountReceived,
        payment_history: paymentHistory,
        receivable_due: receivableDue,
        payment_method: paymentMethod,
        expected_date: expectedDate,
        notes,
        phone,
        status
      };

      if (idVal) {
        recordObj.id = parseInt(idVal, 10);
      }

      await saveRecord(recordObj);
      closeRecordModal();
    }

    // Quick Pay Modal
    function openQuickPayModal(id) {
      const rec = allRecords.find(r => r.id === id);
      if (!rec) return;

      const bill = parseFloat(rec.total_bill || 0);
      const rcvd = parseFloat(rec.amount_received || 0);
      const due = parseFloat(rec.receivable_due != null ? rec.receivable_due : (bill - rcvd));

      document.getElementById('qp-record-id').value = rec.id;
      document.getElementById('qp-client-name').textContent = rec.client_name;
      document.getElementById('qp-total-bill').textContent = `৳ ${formatBDT(bill)}`;
      document.getElementById('qp-amount-received').textContent = `৳ ${formatBDT(rcvd)}`;
      document.getElementById('qp-current-due').textContent = `৳ ${formatBDT(due)}`;

      document.getElementById('qp-payment-amount').value = due > 0 ? due : '';
      document.getElementById('qp-payment-method').value = rec.payment_method || 'bKash';
      document.getElementById('qp-notes').value = '';

      document.getElementById('quick-pay-modal').classList.add('active');
    }

    function closeQuickPayModal() {
      document.getElementById('quick-pay-modal').classList.remove('active');
    }

    async function handleQuickPaySubmit(e) {
      e.preventDefault();
      const id = parseInt(document.getElementById('qp-record-id').value, 10);
      const amount = parseFloat(document.getElementById('qp-payment-amount').value || 0);
      const method = document.getElementById('qp-payment-method').value;
      const notes = document.getElementById('qp-notes').value.trim();

      if (amount <= 0) {
        alert('Payment amount must be greater than 0.');
        return;
      }

      await addIncrementalPayment(id, amount, method, notes);
      closeQuickPayModal();
    }

    // Receipt Modal
    function openReceiptModal(id) {
      const rec = allRecords.find(r => r.id === id);
      if (!rec) return;

      const bill = parseFloat(rec.total_bill || 0);
      const rcvd = parseFloat(rec.amount_received || 0);
      const due = parseFloat(rec.receivable_due != null ? rec.receivable_due : (bill - rcvd));

      document.getElementById('rcpt-inv-no').textContent = rec.invoice_no || `INV-${rec.id}`;
      document.getElementById('rcpt-date').textContent = formatDateDisplay(rec.date);
      document.getElementById('rcpt-client-name').textContent = rec.client_name;
      document.getElementById('rcpt-bill').textContent = `৳ ${formatBDT(bill)}`;
      document.getElementById('rcpt-received').textContent = `৳ ${formatBDT(rcvd)}`;
      document.getElementById('rcpt-due').textContent = due <= 0 ? '৳ 0 (Paid)' : `৳ ${formatBDT(due)}`;
      document.getElementById('rcpt-method').textContent = rec.payment_method || 'Cash / bKash';
      document.getElementById('rcpt-notes').textContent = rec.notes || 'No notes';

      document.getElementById('receipt-modal').classList.add('active');
    }

    function closeReceiptModal() {
      document.getElementById('receipt-modal').classList.remove('active');
    }

    async function downloadReceiptAsImage() {
      const target = document.querySelector('#printable-receipt-content .receipt-container');
      if (!target) return;
      if (!window.html2canvas) {
        showToast('Image generator is still loading, please try again.', 'error');
        return;
      }
      const btn = document.getElementById('btn-save-receipt-img');
      const origHtml = btn ? btn.innerHTML : '';
      if (btn) {
        btn.disabled = true;
        btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Saving...</span>';
      }
      try {
        const canvas = await window.html2canvas(target, {
          scale: 3,
          useCORS: true,
          logging: false,
          backgroundColor: '#ffffff'
        });
        const clientRaw = (document.getElementById('rcpt-client-name')?.textContent || 'customer').trim();
        const safeName = clientRaw.replace(/[^a-zA-Z0-9_-]+/g, '-').toLowerCase() || 'customer';
        const link = document.createElement('a');
        link.download = `Offside-Receipt-${safeName}.png`;
        link.href = canvas.toDataURL('image/png');
        link.click();
        showToast('Receipt saved as PNG image!', 'success');
      } catch (err) {
        console.error('Receipt image export failed:', err);
        showToast('Could not save receipt image.', 'error');
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.innerHTML = origHtml;
        }
      }
    }

    function printReceiptDirectly() {
      const content = document.getElementById('printable-receipt-content').innerHTML;
      const win = window.open('', '_blank', 'width=600,height=700');
      win.document.write(`
        <!DOCTYPE html>
        <html>
        <head>
          <title>Money Receipt - Offside Exports</title>
          <style>
            * { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; box-sizing: border-box; }
            body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; padding: 24px; background: #f8fafc; }
            .receipt-container { max-width: 460px; margin: 0 auto; }
            .text-right { text-align: right; }
          </style>
        </head>
        <body>
          ${content}
          <script>
            window.onload = function() { window.print(); window.close(); }
          <\/script>
        </body>
        </html>
      `);
      win.document.close();
    }

    // WhatsApp Message Generator
    function sendWhatsAppReminder(id) {
      const rec = allRecords.find(r => r.id === id);
      if (!rec) return;

      const bill = parseFloat(rec.total_bill || 0);
      const rcvd = parseFloat(rec.amount_received || 0);
      const due = parseFloat(rec.receivable_due != null ? rec.receivable_due : (bill - rcvd));

      const message = `Assalamu Alaikum ${rec.client_name},
Greetings from Offside Exports. Here is your order statement summary:

• Total Bill: ৳ ${formatBDT(bill)}
• Received: ৳ ${formatBDT(rcvd)}
• Balance Due: ৳ ${formatBDT(due)}

You may send any remaining balance via:
• bKash: 01834093932
• Rocket: 018927170930

After payment, please share the Last 4 Digits or TrxID.
Thank you!
— Offside Exports (ESTD 2026)`;

      const encodedMsg = encodeURIComponent(message);
      const phoneDigits = (rec.phone || '').replace(/[^0-9]/g, '');
      const waUrl = phoneDigits ? `https://wa.me/88${phoneDigits}?text=${encodedMsg}` : `https://wa.me/?text=${encodedMsg}`;
      window.open(waUrl, '_blank');
    }

    // Number copy helper
    function copyPaymentNumber(number, name) {
      navigator.clipboard.writeText(number).then(() => {
        showToast(`📋 ${name} number copied: ${number}`);
      }).catch(() => {
        prompt(`Copy number:`, number);
      });
    }

    // Export to Excel / CSV
    function exportToExcelCSV() {
      if (isServerApiAvailable) {
        window.open(`${XAMPP_API}?action=export_csv`, '_blank');
        return;
      }
      if (allRecords.length === 0) {
        alert('No customer records available to export.');
        return;
      }

      let csv = '\uFEFFDate,Client Name,Invoice / Order No,Total Bill (BDT),Amount Received (BDT),Receivable / Due (BDT),Payment Method,Expected Payment Date,Status,Notes,Phone\r\n';

      allRecords.forEach(r => {
        const bill = parseFloat(r.total_bill || 0);
        const rcvd = parseFloat(r.amount_received || 0);
        const due = parseFloat(r.receivable_due != null ? r.receivable_due : (bill - rcvd));
        const status = r.status || computeStatus(bill, rcvd);

        csv += `"${r.date || ''}","${r.client_name || ''}","${r.invoice_no || ''}",${bill},${rcvd},${due},"${r.payment_method || ''}","${r.expected_date || ''}","${status}","${(r.notes || '').replace(/"/g, '""')}","${r.phone || ''}"\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Exports_Accounts_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 Customer Ledger CSV downloaded');
    }

    // Print Table Report
    function printTableReport() {
      window.print();
    }

    // Backup & Restore
    function openBackupModal() {
      document.getElementById('backup-modal').classList.add('active');
    }

    function closeBackupModal() {
      document.getElementById('backup-modal').classList.remove('active');
    }

    function downloadJSONBackup() {
      const data = {
        app: "Offside Exports Ledger",
        version: "1.0",
        timestamp: new Date().toISOString(),
        total_records: allRecords.length,
        records: allRecords
      };
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Database_Backup_${new Date().toISOString().split('T')[0]}.json`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('💾 Database JSON backup downloaded');
    }

    function handleRestoreFile(e) {
      const file = e.target.files[0];
      if (!file) return;

      const reader = new FileReader();
      reader.onload = async function(evt) {
        try {
          const parsed = JSON.parse(evt.target.result);
          const recordsToRestore = parsed.records || parsed;
          if (Array.isArray(recordsToRestore) && recordsToRestore.length > 0) {
            if (confirm(`Restore ${recordsToRestore.length} customer records from this backup file into the cloud database?`)) {
              if (rtdb) {
                const map = {};
                recordsToRestore.forEach(r => { if (r && r.id) map[r.id] = r; });
                rtdb.ref("records").set(map);
              }
              if (isServerApiAvailable) {
                try {
                  const res = await fetch('/api/restore', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ records: recordsToRestore })
                  });
                  const result = await res.json();
                  if (result.success) {
                    allRecords = recordsToRestore;
                    saveLocalCache(allRecords);
                    refreshUI();
                    closeBackupModal();
                    showToast('✅ Backup restored to cloud database!');
                    return;
                  }
                } catch (err) {
                  console.warn('API restore failed, applying locally', err);
                }
              }

              persistRecords(recordsToRestore);
              closeBackupModal();
              showToast('✅ Backup data restored!');
            }
          } else {
            alert('Invalid backup file or no records found.');
          }
        } catch (err) {
          alert('Failed to read file: ' + err.message);
        }
      };
      reader.readAsText(file);
    }

    // ==========================================================================
    // OFFSIDE EXPORTS INVOICE GENERATOR ENGINE (CLOUD SYNC + PDF/PNG/PRINT)
    // ==========================================================================
    const INVOICE_STORAGE_KEY = 'offside_saved_invoices_v1';
    let allSavedInvoices = [];
    let currentInvFilter = 'all';
    let invFormInitialized = false;

    function generateUniqueInvoiceNumber() {
      const yr = new Date().getFullYear();
      const taken = new Set((allSavedInvoices || []).map(i => String(i.invoiceNumber || '').trim()));
      for (let attempt = 0; attempt < 30; attempt++) {
        const code = Math.floor(1000 + Math.random() * 9000);
        const candidate = `OE-${yr}-${code}`;
        if (candidate !== 'OE-2026-1001' && candidate !== 'OE-2026-0001' && !taken.has(candidate)) {
          return candidate;
        }
      }
      return `OE-${yr}-${String(Date.now()).slice(-5)}`;
    }

    let currentInvState = {
      id: null,
      invoiceNumber: generateUniqueInvoiceNumber(),
      date: formatLocalDateISO(new Date()),
      customerName: '',
      customerPhone: '',
      customerAddress: '',
      deliveryZone: 'Inside Dhaka',
      deliveryFee: 80,
      discount: 0,
      items: [
        { name: 'Oversized Heavyweight Tee', size: 'L', qty: 1, unitPrice: 750, total: 750 }
      ],
      subtotal: 750,
      totalAmount: 830,
      paidAmount: 0,
      dueAmount: 830,
      paymentMethod: 'Cash on Delivery (COD)',
      paymentStatus: 'Unpaid',
      createdAt: Date.now()
    };

    function loadInvoicesFromLocalStorage() {
      try {
        const raw = localStorage.getItem(INVOICE_STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (Array.isArray(parsed)) return parsed;
        }
      } catch (e) {
        console.error('Invoice localStorage read failed:', e);
      }
      return [];
    }

    function saveInvoicesToLocalStorage(list) {
      try {
        localStorage.setItem(INVOICE_STORAGE_KEY, JSON.stringify(list));
      } catch (e) {
        console.error('Invoice localStorage write failed:', e);
      }
    }

    function initInvoiceRealtime() {
      if (!activeUnlockedUid) return;
      allSavedInvoices = loadInvoicesFromLocalStorage() || [];
      invUpdateCountsAndKPIs();

      if (rtdb) {
        rtdb.ref('invoices').on('value', (snapshot) => {
          const val = snapshot.val();
          let list = [];
          if (val) {
            if (Array.isArray(val)) {
              list = val.filter(item => item != null);
            } else if (typeof val === 'object') {
              list = Object.values(val);
            }
            list.sort((a, b) => Number(b.updatedAt || b.createdAt || b.id || 0) - Number(a.updatedAt || a.createdAt || a.id || 0));
          }
          allSavedInvoices = list;
          saveInvoicesToLocalStorage(allSavedInvoices);
          invUpdateCountsAndKPIs();

          // Ensure unsaved blank draft never reuses an already-saved invoice number
          if (
            !currentInvState.id &&
            !isInvoiceAlreadyBooked(currentInvState) &&
            !(currentInvState.customerName || '').trim() &&
            allSavedInvoices.some(i => String(i.invoiceNumber || '') === String(currentInvState.invoiceNumber || ''))
          ) {
            currentInvState.invoiceNumber = generateUniqueInvoiceNumber();
            const numInp = document.getElementById('inv-number-input');
            if (numInp) numInp.value = currentInvState.invoiceNumber;
            invUpdatePreview();
            invRenderSteadfastBanner();
          }

          if (currentMainTab === 'invoice') {
            invRenderSavedTable();
          }
        }, (err) => {
          console.warn('Firebase invoices sync error:', err);
          handleRealtimePermissionError(err);
        });
      }
    }

    function invSwitchSubTab(subTab) {
      const builder = document.getElementById('inv-subview-builder');
      const saved = document.getElementById('inv-subview-saved');
      const btnB = document.getElementById('inv-subbtn-builder');
      const btnS = document.getElementById('inv-subbtn-saved');

      if (builder) builder.style.display = (subTab === 'builder') ? 'block' : 'none';
      if (saved) saved.style.display = (subTab === 'saved') ? 'block' : 'none';
      if (btnB) btnB.classList.toggle('active', subTab === 'builder');
      if (btnS) btnS.classList.toggle('active', subTab === 'saved');

      if (subTab === 'saved') {
        invRenderSavedTable();
      }
    }

    function invInitForm(forceRebind = false) {
      if (invFormInitialized && !forceRebind) {
        invUpdatePreview();
        return;
      }
      invFormInitialized = true;

      if (!currentInvState.date) {
        currentInvState.date = formatLocalDateISO(new Date());
      }

      if (!currentInvState.invoiceNumber) {
        currentInvState.invoiceNumber = generateUniqueInvoiceNumber();
      }
      document.getElementById('inv-number-input').value = currentInvState.invoiceNumber;
      document.getElementById('inv-date-input').value = currentInvState.date;
      document.getElementById('inv-cust-name').value = currentInvState.customerName || '';
      document.getElementById('inv-cust-phone').value = currentInvState.customerPhone || '';
      document.getElementById('inv-cust-address').value = currentInvState.customerAddress || '';
      document.getElementById('inv-fee-delivery').value = currentInvState.deliveryFee !== undefined ? currentInvState.deliveryFee : 80;
      document.getElementById('inv-fee-discount').value = currentInvState.discount || 0;
      document.getElementById('inv-fee-paid').value = currentInvState.paidAmount || 0;

      // Sync Delivery Zone select cleanly
      const zoneSel = document.getElementById('inv-delivery-zone');
      if (zoneSel) {
        const feeStr = String(currentInvState.deliveryFee !== undefined ? currentInvState.deliveryFee : 80);
        const matchOpt =
          Array.from(zoneSel.options).find(o => o.value === feeStr && (currentInvState.deliveryZone || '').toLowerCase().includes(o.text.split('(')[0].trim().toLowerCase())) ||
          Array.from(zoneSel.options).find(o => o.value === feeStr && o.value !== 'custom');
        zoneSel.value = matchOpt ? matchOpt.value : 'custom';
      }

      document.querySelectorAll('input[name="inv-pay-method"]').forEach(r => {
        r.checked = (r.value === currentInvState.paymentMethod);
      });
      document.querySelectorAll('input[name="inv-pay-status"]').forEach(r => {
        r.checked = (r.value === currentInvState.paymentStatus);
      });

      invRenderProductsForm();
      invHandleCalculations();
      invRenderSteadfastBanner();
    }

    function invRegenerateNumber() {
      const newNum = generateUniqueInvoiceNumber();
      currentInvState.id = null;
      currentInvState.invoiceNumber = newNum;
      delete currentInvState.steadfastConsignmentId;
      delete currentInvState.steadfastTrackingCode;
      delete currentInvState.steadfastTrackingLink;
      delete currentInvState.steadfastStatus;
      delete currentInvState.steadfastInvoiceNo;
      delete currentInvState.steadfastBookedAt;
      delete currentInvState.steadfastLastError;
      document.getElementById('inv-number-input').value = newNum;
      invUpdatePreview();
      invRenderSteadfastBanner();
      showToast('🆕 Generated new invoice number: ' + newNum);
    }

    function invHandleFieldChange() {
      currentInvState.customerName = document.getElementById('inv-cust-name').value;
      currentInvState.customerPhone = document.getElementById('inv-cust-phone').value;
      currentInvState.customerAddress = document.getElementById('inv-cust-address').value;
      currentInvState.invoiceNumber = document.getElementById('inv-number-input').value || 'OE-0000';
      currentInvState.date = document.getElementById('inv-date-input').value || formatLocalDateISO(new Date());
      invUpdatePreview();
      invRenderSteadfastBanner();
    }

    function invHandleZoneChange() {
      const sel = document.getElementById('inv-delivery-zone');
      const val = sel.value;
      currentInvState.deliveryZone = sel.options[sel.selectedIndex].text.split('(')[0].trim();
      if (val !== 'custom') {
        const fee = parseFloat(val) || 0;
        document.getElementById('inv-fee-delivery').value = fee;
        currentInvState.deliveryFee = fee;
        invHandleCalculations();
      } else {
        invUpdatePreview();
      }
    }

    function invHandlePaymentChange() {
      const checked = document.querySelector('input[name="inv-pay-method"]:checked');
      if (checked) {
        currentInvState.paymentMethod = checked.value;
        invUpdatePreview();
      }
    }

    function invHandleStatusChange() {
      const checked = document.querySelector('input[name="inv-pay-status"]:checked');
      if (checked) {
        currentInvState.paymentStatus = checked.value;
        invUpdatePreview();
      }
    }

    function invRenderProductsForm() {
      const tbody = document.getElementById('inv-form-products-body');
      if (!tbody) return;
      tbody.innerHTML = '';

      currentInvState.items.forEach((item, idx) => {
        const sizes = ['S', 'M', 'L', 'XL', 'XXL', '3XL', '28', '30', '32', '34', '36', 'Free Size', 'Custom'];
        const sizeOpts = sizes.map(s => `<option value="${s}" ${item.size === s ? 'selected' : ''}>${s}</option>`).join('');

        const tr = document.createElement('tr');
        tr.className = 'inv-product-row-form';
        tr.innerHTML = `
          <td>
            <input type="text" class="form-control" style="padding: 8px 10px;" value="${escapeHtml(item.name)}" placeholder="Item description..." oninput="invUpdateItemField(${idx}, 'name', this.value)">
          </td>
          <td>
            <select class="form-control" style="padding: 8px 6px;" onchange="invUpdateItemField(${idx}, 'size', this.value)">${sizeOpts}</select>
          </td>
          <td>
            <input type="number" class="form-control" style="padding: 8px 6px; text-align: center;" min="1" value="${item.qty}" oninput="invUpdateItemField(${idx}, 'qty', this.value)">
          </td>
          <td>
            <input type="number" class="form-control" style="padding: 8px 8px;" min="0" value="${item.unitPrice}" oninput="invUpdateItemField(${idx}, 'unitPrice', this.value)">
          </td>
          <td>
            <span id="inv-row-total-${idx}" style="font-weight: 700; color: var(--accent-blue); white-space: nowrap;">৳ ${formatBDT(item.qty * item.unitPrice)}</span>
          </td>
          <td style="text-align: center;">
            <button type="button" class="inv-btn-trash" onclick="invRemoveProductRow(${idx})" title="Remove Item">
              <i class="fa-solid fa-trash-can"></i>
            </button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function invUpdateItemField(index, field, value) {
      if (!currentInvState.items[index]) return;
      if (field === 'qty') {
        currentInvState.items[index].qty = Math.max(1, parseInt(value, 10) || 1);
      } else if (field === 'unitPrice') {
        currentInvState.items[index].unitPrice = Math.max(0, parseFloat(value) || 0);
      } else {
        currentInvState.items[index][field] = value;
      }
      const lineTotal = currentInvState.items[index].qty * currentInvState.items[index].unitPrice;
      currentInvState.items[index].total = lineTotal;

      // Update ONLY row line total text so typing never drops focus!
      const elLineTotal = document.getElementById(`inv-row-total-${index}`);
      if (elLineTotal) elLineTotal.textContent = `৳ ${formatBDT(lineTotal)}`;

      invHandleCalculations();
    }

    function invAddProductRow(name = 'New Clothing Item', size = 'L', qty = 1, unitPrice = 500) {
      currentInvState.items.push({
        name,
        size,
        qty: parseInt(qty, 10) || 1,
        unitPrice: parseFloat(unitPrice) || 0,
        total: (parseInt(qty, 10) || 1) * (parseFloat(unitPrice) || 0)
      });
      invRenderProductsForm();
      invHandleCalculations();
    }

    function invQuickAddProduct(name, size, qty, price) {
      invAddProductRow(name, size, qty, price);
      showToast(`✅ Added ${name} to invoice!`);
    }

    function invRemoveProductRow(index) {
      if (currentInvState.items.length <= 1) {
        showToast('⚠️ Invoice must have at least 1 product item!');
        return;
      }
      currentInvState.items.splice(index, 1);
      invRenderProductsForm();
      invHandleCalculations();
    }

    function invHandleCalculations() {
      let subtotal = 0;
      currentInvState.items.forEach(item => {
        subtotal += (Number(item.qty || 1) * Number(item.unitPrice || 0));
      });
      currentInvState.subtotal = subtotal;

      const deliveryFee = parseFloat(document.getElementById('inv-fee-delivery')?.value || 0) || 0;
      const discount = parseFloat(document.getElementById('inv-fee-discount')?.value || 0) || 0;
      const paidAmount = parseFloat(document.getElementById('inv-fee-paid')?.value || 0) || 0;

      currentInvState.deliveryFee = deliveryFee;
      currentInvState.discount = discount;
      const totalAmount = Math.max(0, subtotal + deliveryFee - discount);
      currentInvState.totalAmount = totalAmount;
      currentInvState.paidAmount = paidAmount;
      const dueAmount = Math.max(0, totalAmount - paidAmount);
      currentInvState.dueAmount = dueAmount;

      let status = 'Unpaid';
      if (dueAmount === 0 && totalAmount > 0) status = 'Paid';
      else if (paidAmount > 0 && dueAmount > 0) status = 'Partially Paid';
      currentInvState.paymentStatus = status;

      document.querySelectorAll('input[name="inv-pay-status"]').forEach(r => {
        r.checked = (r.value === status);
      });

      document.getElementById('inv-form-calc-subtotal').textContent = `৳ ${formatBDT(subtotal)}`;
      document.getElementById('inv-form-calc-delivery').textContent = `+ ৳ ${formatBDT(deliveryFee)}`;
      document.getElementById('inv-form-calc-discount').textContent = `- ৳ ${formatBDT(discount)}`;
      document.getElementById('inv-form-calc-total').textContent = `৳ ${formatBDT(totalAmount)}`;
      document.getElementById('inv-form-calc-paid').textContent = `৳ ${formatBDT(paidAmount)}`;
      document.getElementById('inv-form-calc-due').textContent = `৳ ${formatBDT(dueAmount)}`;

      invUpdatePreview();
    }

    function invUpdatePreview() {
      const elNum = document.getElementById('inv-prev-number');
      if (!elNum) return;

      elNum.textContent = currentInvState.invoiceNumber || 'OE-2026-1001';

      let formattedDate = currentInvState.date || '';
      try {
        const parts = formattedDate.split('-');
        if (parts.length === 3) {
          const dt = new Date(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10));
          formattedDate = dt.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
        }
      } catch (e) {}
      document.getElementById('inv-prev-date').textContent = formattedDate;

      document.getElementById('inv-prev-cust-name').textContent = (currentInvState.customerName || '').trim() || 'Customer Name';
      document.getElementById('inv-prev-cust-phone').textContent = (currentInvState.customerPhone || '').trim() || '01XXXXXXXXX';
      document.getElementById('inv-prev-cust-address').textContent = (currentInvState.customerAddress || '').trim() || 'Delivery Address';
      document.getElementById('inv-prev-pay-method').textContent = currentInvState.paymentMethod || 'Cash on Delivery (COD)';
      document.getElementById('inv-prev-delivery-zone').textContent = currentInvState.deliveryZone || 'Standard Delivery';

      const status = currentInvState.paymentStatus || 'Unpaid';
      document.getElementById('inv-prev-status-text').textContent = status.toUpperCase();
      const stamp = document.getElementById('inv-prev-status-stamp');
      stamp.className = 'inv-status-stamp ' + (status === 'Paid' ? 'paid' : (status === 'Partially Paid' ? 'partial' : 'unpaid'));

      const tbody = document.getElementById('inv-prev-products-body');
      tbody.innerHTML = '';
      currentInvState.items.forEach((item, idx) => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td style="font-weight: 600; color: #64748b;">${idx + 1}</td>
          <td><div class="inv-doc-item-name">${escapeHtml(item.name || '-')}</div></td>
          <td><span class="inv-doc-size-badge">${escapeHtml(item.size || '-')}</span></td>
          <td style="font-weight: 600;">${item.qty}</td>
          <td>৳ ${formatBDT(item.unitPrice)}</td>
          <td class="text-right" style="font-weight: 700; color: #0f172a;">৳ ${formatBDT(item.qty * item.unitPrice)}</td>
        `;
        tbody.appendChild(tr);
      });

      document.getElementById('inv-prev-subtotal').textContent = `৳ ${formatBDT(currentInvState.subtotal)}`;
      document.getElementById('inv-prev-delivery').textContent = `+ ৳ ${formatBDT(currentInvState.deliveryFee)}`;

      const discRow = document.getElementById('inv-prev-discount-row');
      if (currentInvState.discount > 0) {
        discRow.style.display = 'table-row';
        document.getElementById('inv-prev-discount').textContent = `- ৳ ${formatBDT(currentInvState.discount)}`;
      } else {
        discRow.style.display = 'none';
      }

      document.getElementById('inv-prev-total').textContent = `৳ ${formatBDT(currentInvState.totalAmount)}`;
      document.getElementById('inv-prev-paid').textContent = `৳ ${formatBDT(currentInvState.paidAmount)}`;
      document.getElementById('inv-prev-due').textContent = `৳ ${formatBDT(currentInvState.dueAmount)}`;

      const sumMethod = document.getElementById('inv-prev-sum-method');
      const sumStatus = document.getElementById('inv-prev-sum-status');
      const sumPaid = document.getElementById('inv-prev-sum-paid');
      const sumDue = document.getElementById('inv-prev-sum-due-alt');

      if (sumMethod) sumMethod.textContent = currentInvState.paymentMethod;
      if (sumStatus) {
        sumStatus.textContent = status;
        sumStatus.style.color = (status === 'Paid') ? '#059669' : ((status === 'Partially Paid') ? '#d97706' : '#dc2626');
      }
      if (sumPaid) sumPaid.textContent = `৳ ${formatBDT(currentInvState.paidAmount)}`;
      if (sumDue) sumDue.textContent = `৳ ${formatBDT(currentInvState.dueAmount)}`;
    }

    async function invSaveCurrent(showNotice = true, opts = {}) {
      invHandleFieldChange();
      invHandleCalculations();
      const name = (currentInvState.customerName || '').trim();
      if (!name) {
        showToast('⚠️ Enter customer name before saving!');
        document.getElementById('inv-cust-name')?.focus();
        return false;
      }

      if (!currentInvState.id) {
        currentInvState.id = Date.now();
        currentInvState.createdAt = Date.now();
      }
      currentInvState.updatedAt = Date.now();

      const invoiceObj = JSON.parse(JSON.stringify(currentInvState));

      if (rtdb) {
        try {
          await rtdb.ref('invoices/' + invoiceObj.id).set(invoiceObj);
        } catch (err) {
          console.warn('Firebase invoice save error:', err);
        }
      }

      const idx = allSavedInvoices.findIndex(i => Number(i.id) === Number(invoiceObj.id));
      if (idx !== -1) {
        allSavedInvoices[idx] = invoiceObj;
      } else {
        allSavedInvoices.unshift(invoiceObj);
      }
      saveInvoicesToLocalStorage(allSavedInvoices);
      invUpdateCountsAndKPIs();
      invRenderSavedTable();

      invRenderSteadfastBanner();
      await syncInvoiceToLedgerAndProfit(invoiceObj);

      if (showNotice) {
        showToast(`✅ Invoice #${invoiceObj.invoiceNumber} saved & synced to Ledger!`);
      }

      if (!opts.skipSteadfastAuto && isAutoSteadfastActive('save') && steadfastSettings.relayUrl && !isInvoiceAlreadyBooked(currentInvState)) {
        invSendCurrentToSteadfast({ autoTriggered: true });
      }
      return true;
    }

    function invResetForm(confirmPrompt = true) {
      if (confirmPrompt && !confirm('Clear current fields and start a blank invoice?')) {
        return;
      }

      const nextNum = generateUniqueInvoiceNumber();
      currentInvState = {
        id: null,
        invoiceNumber: nextNum,
        date: formatLocalDateISO(new Date()),
        customerName: '',
        customerPhone: '',
        customerAddress: '',
        deliveryZone: 'Inside Dhaka',
        deliveryFee: 80,
        discount: 0,
        items: [
          { name: 'Oversized Heavyweight Tee', size: 'L', qty: 1, unitPrice: 750, total: 750 }
        ],
        subtotal: 750,
        totalAmount: 830,
        paidAmount: 0,
        dueAmount: 830,
        paymentMethod: 'Cash on Delivery (COD)',
        paymentStatus: 'Unpaid',
        createdAt: Date.now()
      };

      invInitForm(true);
      invRenderSteadfastBanner();
      showToast('🆕 Blank invoice form ready!');
    }

    function invLoadIntoEditor(id) {
      const found = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (!found) return;
      currentInvState = JSON.parse(JSON.stringify(found));
      invInitForm(true);
      invSwitchSubTab('builder');
      showToast(`✏️ Loaded Invoice #${found.invoiceNumber} into editor!`);
    }

    async function invDeleteSaved(id) {
      const targetId = Number(id);
      const found = allSavedInvoices.find(i => Number(i.id) === targetId);
      if (!found) return;

      if (!confirm(`Are you sure you want to delete Invoice #${found.invoiceNumber} (${found.customerName})?`)) {
        return;
      }

      if (rtdb) {
        try {
          await rtdb.ref('invoices/' + targetId).remove();
        } catch (err) {
          console.warn('Firebase invoice delete error:', err);
        }
      }

      allSavedInvoices = allSavedInvoices.filter(i => Number(i.id) !== targetId);
      saveInvoicesToLocalStorage(allSavedInvoices);
      invUpdateCountsAndKPIs();
      invRenderSavedTable();
      showToast(`🗑️ Invoice #${found.invoiceNumber} deleted`);
    }

    // Create fixed-width offscreen A4 clone so PNG & PDF look razor-sharp on BOTH mobile phones & desktops
    function invCreateCaptureClone() {
      const src = document.getElementById('inv-preview-container');
      const wrap = document.createElement('div');
      wrap.style.position = 'fixed';
      wrap.style.left = '-99999px';
      wrap.style.top = '0';
      wrap.style.width = '794px';
      wrap.style.background = '#ffffff';
      wrap.style.zIndex = '-1';

      const clone = src.cloneNode(true);
      clone.removeAttribute('id');
      clone.style.width = '794px';
      clone.style.maxWidth = '794px';
      clone.style.boxShadow = 'none';
      clone.style.borderRadius = '0';
      wrap.appendChild(clone);
      document.body.appendChild(wrap);
      return { wrap, clone };
    }

    function invDownloadPDF() {
      const safeName = (currentInvState.invoiceNumber || 'OE-INVOICE').replace(/[^a-zA-Z0-9_-]/g, '-');
      showToast('📄 Generating high-resolution A4 PDF...');

      if (!window.html2pdf) {
        showToast('ℹ️ Opening print dialog (select Save as PDF)');
        invPrintDoc();
        return;
      }

      const { wrap, clone } = invCreateCaptureClone();
      const opt = {
        margin: [4, 4, 4, 4],
        filename: `OFFSIDE-EXPORTS-Invoice-${safeName}.pdf`,
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2, useCORS: true, logging: false, backgroundColor: '#ffffff', windowWidth: 794 },
        jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
      };

      window.html2pdf().set(opt).from(clone).save().then(() => {
        wrap.remove();
        showToast('✅ Invoice PDF downloaded!');
        invMaybeAutoSendOnDownload();
      }).catch(err => {
        console.error(err);
        wrap.remove();
        invPrintDoc();
      });
    }

    function invDownloadPNG() {
      const safeName = (currentInvState.invoiceNumber || 'OE-INVOICE').replace(/[^a-zA-Z0-9_-]/g, '-');
      showToast('🖼️ Generating high-resolution PNG image...');

      if (!window.html2canvas) {
        showToast('⚠️ Export library unavailable offline; opening print view.');
        invPrintDoc();
        return;
      }

      const { wrap, clone } = invCreateCaptureClone();
      window.html2canvas(clone, {
        scale: 2,
        useCORS: true,
        backgroundColor: '#ffffff',
        windowWidth: 794
      }).then(canvas => {
        const imgData = canvas.toDataURL('image/png');
        const link = document.createElement('a');
        link.download = `OFFSIDE-EXPORTS-Invoice-${safeName}.png`;
        link.href = imgData;
        document.body.appendChild(link);
        link.click();
        link.remove();
        wrap.remove();
        showToast('✅ Invoice PNG downloaded and ready to share!');
        invMaybeAutoSendOnDownload();
      }).catch(err => {
        console.error(err);
        wrap.remove();
        showToast('⚠️ Image generation issue; using Print view instead.');
      });
    }

    function invPrintDoc() {
      const container = document.getElementById('inv-preview-container');
      if (!container) return;
      const win = window.open('', '_blank', 'width=850,height=950');
      if (!win) {
        window.print();
        return;
      }

      const styleTags = Array.from(document.querySelectorAll('style, link[rel="stylesheet"]'))
        .map(el => el.outerHTML)
        .join('\n');

      win.document.write(`<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Invoice #${escapeHtml(currentInvState.invoiceNumber || 'OE-INVOICE')} - OFFSIDE EXPORTS</title>
  ${styleTags}
  <style>
    body { background: #ffffff !important; padding: 0 !important; margin: 0 !important; color: #0f172a !important; }
    #inv-preview-container { box-shadow: none !important; margin: 0 auto !important; max-width: 794px !important; width: 100% !important; min-height: auto !important; }
    @page { size: A4 portrait; margin: 6mm; }
  </style>
</head>
<body>
  ${container.outerHTML}
  <script>
    window.onload = function() {
      setTimeout(function() { window.print(); }, 350);
    };
  <\/script>
</body>
</html>`);
      win.document.close();
    }

    function invShareWhatsApp() {
      const custName = (currentInvState.customerName || 'Sir/Ma\'am').trim();
      let rawPhone = (currentInvState.customerPhone || '').replace(/[^0-9]/g, '');

      const itemsLines = currentInvState.items
        .map((it, i) => `${i + 1}. ${it.name} (${it.size}) × ${it.qty} = ৳${formatBDT(it.qty * it.unitPrice)}`)
        .join('\n');

      const waTrackUrl = currentInvState.steadfastTrackingLink || (currentInvState.steadfastTrackingCode ? `https://steadfast.com.bd/t/${currentInvState.steadfastTrackingCode}` : '');
      const steadfastLine = isInvoiceAlreadyBooked(currentInvState)
        ? `\nSteadfast Parcel ID: ${currentInvState.steadfastConsignmentId || '-'}${waTrackUrl ? `\nTrack Parcel: ${waTrackUrl}` : ''}\n`
        : '';

      const msg =
`Assalamu Alaikum ${custName},
Here are your Offside Exports order invoice details:

Invoice No: ${currentInvState.invoiceNumber}
Date: ${currentInvState.date}
Address: ${currentInvState.customerAddress || '-'}

Order Items:
${itemsLines}

Delivery Charge: ৳${formatBDT(currentInvState.deliveryFee)}
${currentInvState.discount > 0 ? `Discount: -৳${formatBDT(currentInvState.discount)}\n` : ''}Total Amount: ৳${formatBDT(currentInvState.totalAmount)}
Paid Amount: ৳${formatBDT(currentInvState.paidAmount)}
Balance Due: ৳${formatBDT(currentInvState.dueAmount)} (${currentInvState.paymentStatus})
${steadfastLine}
Payment Methods:
• bKash: 01834093932
• Rocket: 018927170930

Thank you for shopping with us!
— OFFSIDE EXPORTS (ESTD 2026)`;

      let url = `https://wa.me/?text=${encodeURIComponent(msg)}`;
      if (rawPhone) {
        if (rawPhone.startsWith('0')) rawPhone = '88' + rawPhone;
        else if (!rawPhone.startsWith('880')) rawPhone = '880' + rawPhone;
        url = `https://wa.me/${rawPhone}?text=${encodeURIComponent(msg)}`;
      }
      window.open(url, '_blank');
      showToast(`💬 Opened WhatsApp invoice message!`);
    }

    function invSetSavedFilter(val, btn) {
      currentInvFilter = val;
      document.querySelectorAll('#inv-subview-saved .filter-pill').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      invRenderSavedTable();
    }

    function invUpdateCountsAndKPIs() {
      const count = allSavedInvoices.length;
      const badgeHeader = document.getElementById('nav-badge-invoice-count');
      if (badgeHeader) badgeHeader.textContent = count;
      const badgeSub = document.getElementById('inv-saved-tab-count');
      if (badgeSub) badgeSub.textContent = count;

      let totVal = 0, totPaid = 0, totDue = 0;
      allSavedInvoices.forEach(inv => {
        totVal += parseFloat(inv.totalAmount || 0);
        totPaid += parseFloat(inv.paidAmount || 0);
        totDue += parseFloat(inv.dueAmount || 0);
      });

      const elC = document.getElementById('inv-kpi-count');
      if (elC) elC.textContent = count;
      const elT = document.getElementById('inv-kpi-total');
      if (elT) elT.textContent = formatBDT(totVal);
      const elP = document.getElementById('inv-kpi-paid');
      if (elP) elP.textContent = formatBDT(totPaid);
      const elD = document.getElementById('inv-kpi-due');
      if (elD) elD.textContent = formatBDT(totDue);
    }

    function invRenderSavedTable() {
      const tbody = document.getElementById('inv-saved-table-body');
      const emptyEl = document.getElementById('inv-saved-empty');
      if (!tbody) return;
      tbody.innerHTML = '';

      const q = (document.getElementById('inv-saved-search')?.value || '').trim().toLowerCase();

      const filtered = allSavedInvoices.filter(inv => {
        if (currentInvFilter !== 'all' && inv.paymentStatus !== currentInvFilter) return false;
        if (q) {
          const hit = (inv.invoiceNumber || '').toLowerCase().includes(q)
            || (inv.customerName || '').toLowerCase().includes(q)
            || (inv.customerPhone || '').toLowerCase().includes(q)
            || (inv.customerAddress || '').toLowerCase().includes(q);
          if (!hit) return false;
        }
        return true;
      });

      if (filtered.length === 0) {
        if (emptyEl) emptyEl.style.display = 'block';
        return;
      }
      if (emptyEl) emptyEl.style.display = 'none';

      filtered.forEach((inv, idx) => {
        const status = inv.paymentStatus || 'Unpaid';
        let statusBadge = '<span class="badge-status due">Unpaid</span>';
        if (status === 'Paid') statusBadge = '<span class="badge-status paid">Paid</span>';
        else if (status === 'Partially Paid') statusBadge = '<span class="badge-status partial">Partially Paid</span>';

        const itemSummary = Array.isArray(inv.items)
          ? inv.items.map(i => `${i.name} (${i.size}×${i.qty})`).join(', ')
          : '-';

        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td class="text-center" style="color: var(--text-dim); font-size: 0.78rem;">${idx + 1}</td>
          <td style="font-family: 'Outfit', sans-serif; font-weight: 700; color: var(--accent-blue); white-space: nowrap;">${escapeHtml(inv.invoiceNumber)}</td>
          <td style="white-space: nowrap; font-size: 0.82rem; color: var(--text-table-head);">${formatDateDisplay(inv.date)}</td>
          <td>
            <div class="client-cell">
              <span>${escapeHtml(inv.customerName || '-')}</span>
              ${inv.customerPhone ? `<span class="client-sub"><i class="fa-solid fa-phone" style="font-size: 0.65rem;"></i> ${escapeHtml(inv.customerPhone)}</span>` : ''}
            </div>
          </td>
          <td style="max-width: 200px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 0.8rem; color: var(--text-muted);" title="${escapeHtml(itemSummary)}">
            ${escapeHtml(itemSummary)}
          </td>
          <td class="text-right amount-val">৳ ${formatBDT(inv.totalAmount)}</td>
          <td class="text-right amount-val" style="color: var(--accent-green);">৳ ${formatBDT(inv.paidAmount)}</td>
          <td class="text-right">
            <span class="amount-due-highlight ${Number(inv.dueAmount || 0) <= 0 ? 'cleared' : ''}">
              ৳ ${formatBDT(inv.dueAmount)}
            </span>
          </td>
          <td class="text-center">${statusBadge}</td>
          <td class="text-center">${invRenderSteadfastCell(inv)}</td>
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              <button class="action-btn" onclick="invLoadIntoEditor(${inv.id})" title="Open, Edit & Download">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn wa" onclick="invLoadIntoEditor(${inv.id}); setTimeout(invShareWhatsApp, 150);" title="Send via WhatsApp">
                <i class="fa-brands fa-whatsapp"></i>
              </button>
              <button class="action-btn del" onclick="invDeleteSaved(${inv.id})" title="Delete">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function invExportSavedJSON() {
      if (allSavedInvoices.length === 0) {
        alert('No saved invoices available to export.');
        return;
      }
      const blob = new Blob([JSON.stringify(allSavedInvoices, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Exports_Invoices_${formatLocalDateISO(new Date())}.json`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      showToast('💾 All saved invoices exported as JSON backup');
    }

    // ==========================================================================
    // STEADFAST COURIER AUTO-BOOKING, LIVE TRACKING & BULK CSV ENGINE
    // ==========================================================================
    const DEFAULT_STEADFAST_RELAY_URL = 'https://script.google.com/macros/s/AKfycbx_DlDakp04cbHgUwKzGPGTqyOlnZ7L3ZJaGONVm-EWeXEIAFAVxwFclvE3C_m0VptFVQ/exec';
    let steadfastSettings = {
      relayUrl: DEFAULT_STEADFAST_RELAY_URL,
      autoOnSave: true,
      autoOnDownload: true
    };
    let steadfastSettingsRef = null;
    let isBookingSteadfast = false;
    let invSessionAutoSteadfast = null; // local session override for non-admin checkbox convenience

    function normalizeBDPhone(raw) {
      let digits = String(raw || '').replace(/[^0-9]/g, '');
      if (digits.startsWith('8801') && digits.length >= 13) {
        digits = digits.substring(2);
      } else if (digits.startsWith('88') && digits.length === 13) {
        digits = digits.substring(2);
      } else if (digits.length === 10 && digits.startsWith('1')) {
        digits = '0' + digits;
      }
      return digits;
    }

    function isValidBDMobile(phone) {
      return /^01[3-9]\d{8}$/.test(String(phone || ''));
    }

    function isValidSteadfastCid(cid) {
      const s = String(cid || '').trim();
      return Boolean(s && s !== 'BOOKED' && s !== '-' && /^\d+$/.test(s));
    }

    function isInvoiceAlreadyBooked(inv) {
      if (!inv) return false;
      if (inv.steadfastInvoiceNo && inv.invoiceNumber && inv.steadfastInvoiceNo !== inv.invoiceNumber) {
        // Note: if Steadfast auto-suffixed on collision, steadfastInvoiceNo starts with invoiceNumber + '-'
        if (!String(inv.steadfastInvoiceNo).startsWith(String(inv.invoiceNumber) + '-')) {
          return false;
        }
      }
      if (!isValidSteadfastCid(inv.steadfastConsignmentId)) return false;
      const st = String(inv.steadfastStatus || '').toLowerCase();
      if (st === 'cancelled' || st === 'unknown') return false;
      return true;
    }

    function isAutoSteadfastActive(triggerType) {
      if (invSessionAutoSteadfast !== null) return Boolean(invSessionAutoSteadfast);
      if (triggerType === 'save') return Boolean(steadfastSettings.autoOnSave);
      if (triggerType === 'download') return Boolean(steadfastSettings.autoOnDownload);
      return Boolean(steadfastSettings.autoOnSave || steadfastSettings.autoOnDownload);
    }

    function initSteadfastSettingsRealtime() {
      if (!activeUnlockedUid || !rtdb) return;
      steadfastSettingsRef = rtdb.ref('settings/steadfast');
      steadfastSettingsRef.on('value', (snap) => {
        const val = snap.val();
        if (val && typeof val === 'object') {
          const hasExplicitRelay = Object.prototype.hasOwnProperty.call(val, 'relayUrl');
          steadfastSettings = {
            relayUrl: hasExplicitRelay ? String(val.relayUrl || '').trim() : DEFAULT_STEADFAST_RELAY_URL,
            autoOnSave: val.autoOnSave === undefined ? true : Boolean(val.autoOnSave),
            autoOnDownload: val.autoOnDownload === undefined ? true : Boolean(val.autoOnDownload)
          };
        } else {
          steadfastSettings = {
            relayUrl: DEFAULT_STEADFAST_RELAY_URL,
            autoOnSave: true,
            autoOnDownload: true
          };
        }
        invRenderSteadfastBanner();
        invUpdateSteadfastConnectionIndicators();
      }, (err) => {
        console.warn('Steadfast settings sync error:', err);
        handleRealtimePermissionError(err);
      });
      invUpdateSteadfastConnectionIndicators();
    }

    function invUpdateSteadfastConnectionIndicators() {
      const configured = Boolean(steadfastSettings.relayUrl && steadfastSettings.relayUrl.startsWith('https://script.google.com/'));
      const topDot = document.getElementById('sf-conn-dot');
      const topLbl = document.getElementById('sf-topbar-btn-label');
      const modalDot = document.getElementById('sf-modal-dot');
      const modalTxt = document.getElementById('sf-modal-status-text');

      if (topDot) topDot.classList.toggle('connected', configured);
      if (topLbl) topLbl.textContent = configured ? 'Steadfast Ready' : 'Steadfast Setup';
      if (modalDot) modalDot.classList.toggle('connected', configured);
      if (modalTxt) {
        modalTxt.textContent = configured
          ? 'Relay Connected — Ready to auto-book & track Steadfast parcels'
          : 'Not Configured — Connect your secure Google Apps Script Relay below';
      }
    }

    function handleQuickAutoSteadfastToggle(checked) {
      invSessionAutoSteadfast = Boolean(checked);
      if (activeIsSuperAdmin && rtdb && steadfastSettings.relayUrl) {
        rtdb.ref('settings/steadfast').update({
          autoOnSave: checked,
          autoOnDownload: checked,
          updatedAt: Date.now()
        }).catch(() => {});
      }
      showToast(checked
        ? '🚚 Auto-book to Steadfast enabled for Save / Download'
        : '⏸️ Auto-book paused (you can still click "Send to Steadfast" manually)');
    }

    async function copyPlainTextToClipboard(text) {
      const str = String(text || '');
      if (!str) return false;
      try {
        if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
          await navigator.clipboard.writeText(str);
          return true;
        }
      } catch (e) {}
      try {
        const ta = document.createElement('textarea');
        ta.value = str;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.left = '-9999px';
        ta.style.top = '0';
        document.body.appendChild(ta);
        ta.select();
        const ok = document.execCommand('copy');
        ta.remove();
        return Boolean(ok);
      } catch (e) {
        return false;
      }
    }

    function buildSteadfastParcelSlipText(inv) {
      if (!inv || !isInvoiceAlreadyBooked(inv)) return '';
      const cid = String(inv.steadfastConsignmentId || '-').trim();
      const trk = String(inv.steadfastTrackingCode || '').trim();
      const trackUrl = String(inv.steadfastTrackingLink || (trk ? `https://steadfast.com.bd/t/${trk}` : '')).trim();
      const phone = normalizeBDPhone(inv.customerPhone || '') || String(inv.customerPhone || '-').trim();
      const cod = Math.max(0, Math.round(Number(inv.dueAmount || 0)));
      const items = Array.isArray(inv.items)
        ? inv.items.map(it => `${it.name} (${it.size}x${it.qty})`).join(', ')
        : '';
      const lines = [
        `Steadfast Parcel ID: ${cid}`,
        `Invoice: ${inv.invoiceNumber || '-'}`,
        `Customer: ${inv.customerName || '-'} (${phone})`,
        `Address: ${inv.customerAddress || '-'}`,
        `COD: ৳${formatBDT(cod)}`
      ];
      if (items) lines.push(`Items: ${items}`);
      if (trackUrl) lines.push(`Track: ${trackUrl}`);
      return lines.join('\n');
    }

    async function copySteadfastParcelIdOnly(inv) {
      if (!inv || !isInvoiceAlreadyBooked(inv)) {
        return showToast('ℹ️ Book this invoice to Steadfast first to get its Parcel ID.', 'error');
      }
      const cid = String(inv.steadfastConsignmentId || '').trim();
      if (!cid) return showToast('⚠️ Parcel ID unavailable.', 'error');
      const ok = await copyPlainTextToClipboard(cid);
      if (ok) {
        showToast(`📋 Steadfast Parcel ID ${cid} copied!`);
      } else {
        showToast(`Parcel ID: ${cid} — please copy manually if clipboard is blocked.`, 'error');
      }
    }

    async function openSteadfastWhatsAppGroupShare(inv) {
      if (!inv || !isInvoiceAlreadyBooked(inv)) {
        return showToast('ℹ️ Book this invoice to Steadfast first to share its Parcel ID.', 'error');
      }
      const slip = buildSteadfastParcelSlipText(inv);
      await copyPlainTextToClipboard(slip);
      const url = `https://wa.me/?text=${encodeURIComponent(slip)}`;
      window.open(url, '_blank', 'noopener,noreferrer');
      showToast(`💬 Opened WhatsApp with Parcel ID #${inv.steadfastConsignmentId} — pick your group & press Send!`);
    }

    function invCopyCurrentSteadfastId() {
      return copySteadfastParcelIdOnly(currentInvState);
    }

    function invShareCurrentSteadfastWhatsApp() {
      return openSteadfastWhatsAppGroupShare(currentInvState);
    }

    function invCopySavedSteadfastId(id) {
      const inv = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (inv) return copySteadfastParcelIdOnly(inv);
    }

    function invShareSavedSteadfastWhatsApp(id) {
      const inv = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (inv) return openSteadfastWhatsAppGroupShare(inv);
    }

    function invRenderSteadfastBanner() {
      const banner = document.getElementById('inv-sf-status-banner');
      const infoEl = document.getElementById('inv-sf-banner-info');
      const copyBtn = document.getElementById('btn-inv-sf-copy-id');
      const waBtn = document.getElementById('btn-inv-sf-share-wa');
      const trackBtn = document.getElementById('btn-inv-sf-track');
      const sendBtn = document.getElementById('btn-inv-send-steadfast');
      const autoBox = document.getElementById('inv-sf-quick-auto');
      if (!banner || !infoEl) return;

      const isBooked = isInvoiceAlreadyBooked(currentInvState);
      banner.classList.toggle('booked', isBooked);

      if (autoBox) {
        autoBox.checked = isAutoSteadfastActive('download');
      }

      if (copyBtn) copyBtn.classList.toggle('sf-hidden', !isBooked);
      if (waBtn) waBtn.classList.toggle('sf-hidden', !isBooked);
      if (trackBtn) {
        trackBtn.style.display = '';
        trackBtn.classList.toggle('sf-hidden', !isBooked);
      }

      if (isBooked) {
        const cid = escapeHtml(String(currentInvState.steadfastConsignmentId || '-'));
        const trk = escapeHtml(String(currentInvState.steadfastTrackingCode || ''));
        const st = escapeHtml(String(currentInvState.steadfastStatus || 'in_review').replace(/_/g, ' '));
        infoEl.innerHTML = `
          <i class="fa-solid fa-circle-check" style="color: var(--accent-green);"></i>
          <span>Steadfast Booked:</span>
          <span class="sf-badge booked clickable" onclick="invCopyCurrentSteadfastId()" title="Click to copy Parcel ID #${cid}">CID #${cid} <i class="fa-regular fa-copy" style="font-size:0.65rem;opacity:0.85;"></i></span>
          ${trk ? `<span class="sf-badge pending">Track: ${trk}</span>` : ''}
          <span class="sf-badge unbooked" style="text-transform: capitalize;">Status: ${st}</span>
        `;
        if (sendBtn) {
          sendBtn.innerHTML = `<i class="fa-solid fa-check-double"></i> Booked (#${cid})`;
          sendBtn.title = 'Already booked in Steadfast — click to refresh status';
        }
      } else {
        const configured = Boolean(steadfastSettings.relayUrl && steadfastSettings.relayUrl.startsWith('https://script.google.com/'));
        const errHint = currentInvState.steadfastLastError
          ? `<span class="sf-badge err" title="${escapeHtml(currentInvState.steadfastLastError)}"><i class="fa-solid fa-triangle-exclamation"></i> ${escapeHtml(String(currentInvState.steadfastLastError).substring(0, 80))}</span>`
          : '';
        infoEl.innerHTML = `
          <i class="fa-solid fa-truck-fast" style="color: #14b8a6;"></i>
          <span>Steadfast Courier:</span>
          <span class="sf-badge ${configured ? 'unbooked' : 'pending'}">${configured ? 'Ready to Dispatch' : 'Relay Not Setup'}</span>
          ${errHint}
        `;
        if (sendBtn) {
          sendBtn.innerHTML = '<i class="fa-solid fa-truck-fast"></i> Send to Steadfast';
          sendBtn.title = 'Add this parcel to Steadfast Courier now';
        }
      }
    }

    async function callSteadfastRelay(payload, explicitRelayUrl = null) {
      const url = String(explicitRelayUrl || steadfastSettings.relayUrl || '').trim();
      if (!url || !url.startsWith('https://script.google.com/')) {
        throw new Error('Please set a valid Google Apps Script Web App URL (https://script.google.com/...) in Steadfast Settings.');
      }
      if (!fbAuth || !fbAuth.currentUser) {
        throw new Error('Member authentication required.');
      }
      const idToken = await fbAuth.currentUser.getIdToken();
      const resp = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify({ ...payload, idToken })
      });
      const rawText = await resp.text();
      let json = null;
      try {
        json = JSON.parse(rawText);
      } catch (e) {
        throw new Error('Unexpected relay response. Make sure the Web App is deployed with access "Anyone".');
      }
      if (!json || !json.ok) {
        throw new Error((json && json.error) || 'Steadfast API request failed.');
      }
      return json;
    }

    async function invMaybeAutoSendOnDownload() {
      if (!steadfastSettings.relayUrl || !steadfastSettings.relayUrl.startsWith('https://script.google.com/')) {
        return;
      }
      if (!isAutoSteadfastActive('download')) return;
      if (isInvoiceAlreadyBooked(currentInvState)) return;
      await invSendCurrentToSteadfast({ autoTriggered: true });
    }

    async function invSendCurrentToSteadfast(opts = {}) {
      const autoTriggered = Boolean(opts.autoTriggered);
      invHandleFieldChange();
      invHandleCalculations();
      delete currentInvState.steadfastLastError;

      if (!steadfastSettings.relayUrl || !steadfastSettings.relayUrl.startsWith('https://script.google.com/')) {
        if (!autoTriggered) {
          showToast('ℹ️ Setup Steadfast Relay first to enable 1-click booking');
          openSteadfastSettingsModal();
        }
        return false;
      }

      if (isInvoiceAlreadyBooked(currentInvState)) {
        if (!autoTriggered) {
          showToast(`ℹ️ Invoice #${currentInvState.invoiceNumber} is already booked (CID #${currentInvState.steadfastConsignmentId || '-'}). Refreshing status...`);
          await invRefreshCurrentSteadfastStatus();
        }
        return true;
      }

      if (isBookingSteadfast) return false;

      const custName = (currentInvState.customerName || '').trim();
      const custPhone = normalizeBDPhone(currentInvState.customerPhone || '');
      const custAddress = (currentInvState.customerAddress || '').trim();

      if (!custName || !custAddress || !isValidBDMobile(custPhone)) {
        const msg = !isValidBDMobile(custPhone)
          ? 'Valid 11-digit BD mobile number (01XXXXXXXXX) required for Steadfast.'
          : 'Customer Name & Delivery Address are required for Steadfast.';
        currentInvState.steadfastLastError = msg;
        invRenderSteadfastBanner();
        showToast(`⚠️ ${autoTriggered ? 'Auto-book skipped: ' : ''}${msg}`, 'error');
        return false;
      }

      isBookingSteadfast = true;
      const sendBtn = document.getElementById('btn-inv-send-steadfast');
      if (sendBtn) {
        sendBtn.disabled = true;
        sendBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Sending...';
      }

      try {
        // Save invoice first without triggering nested auto-send
        const savedOk = await invSaveCurrent(false, { skipSteadfastAuto: true });
        if (!savedOk) return false;

        if (!autoTriggered) {
          showToast(`🚚 Booking parcel for Invoice #${currentInvState.invoiceNumber} on Steadfast...`);
        }

        const noteSummary = (currentInvState.items || [])
          .map(it => `${it.name} (${it.size}x${it.qty})`)
          .join(', ')
          .substring(0, 480);
        const totalLot = Math.max(1, (currentInvState.items || []).reduce((acc, it) => acc + Math.max(1, Number(it.qty || 1)), 0));

        const res = await callSteadfastRelay({
          action: 'create_order',
          invoice: currentInvState.invoiceNumber,
          recipient_name: custName,
          recipient_phone: custPhone,
          recipient_address: custAddress,
          cod_amount: Math.max(0, Math.round(Number(currentInvState.dueAmount || 0))),
          note: noteSummary || ('Offside Exports Order ' + currentInvState.invoiceNumber),
          item_description: noteSummary.substring(0, 255),
          total_lot: totalLot
        });

        const c = res.consignment || {};
        const cid = String(c.consignment_id || res.consignment_id || '').trim();
        if (!isValidSteadfastCid(cid)) {
          throw new Error('Steadfast did not return a valid numeric Consignment ID. Please check order details and retry.');
        }

        currentInvState.steadfastConsignmentId = cid;
        currentInvState.steadfastTrackingCode = String(c.tracking_code || res.tracking_code || '').trim();
        currentInvState.steadfastTrackingLink = String(c.tracking_link || res.tracking_link || '').trim();
        currentInvState.steadfastStatus = String(c.status || res.delivery_status || 'in_review').trim();
        currentInvState.steadfastInvoiceNo = String(res.usedInvoice || c.invoice || currentInvState.invoiceNumber).trim();
        currentInvState.steadfastBookedAt = Date.now();
        currentInvState.updatedAt = Date.now();
        delete currentInvState.steadfastLastError;

        await invPersistSteadfastMeta(currentInvState);
        invRenderSteadfastBanner();
        invRenderSavedTable();

        const slipText = buildSteadfastParcelSlipText(currentInvState);
        const copiedSlip = slipText ? await copyPlainTextToClipboard(slipText) : false;

        showToast(`✅ Parcel booked in Steadfast! CID #${cid}${copiedSlip ? ' (Parcel ID slip auto-copied!)' : ' — Click "Send ID to WA" to share!'}`);
        return true;
      } catch (err) {
        console.error('Steadfast booking error:', err);
        currentInvState.steadfastLastError = err.message || 'Unknown Steadfast error';
        invRenderSteadfastBanner();
        showToast('❌ Steadfast error: ' + currentInvState.steadfastLastError, 'error');
        return false;
      } finally {
        isBookingSteadfast = false;
        if (sendBtn) sendBtn.disabled = false;
        invRenderSteadfastBanner();
      }
    }

    async function invPersistSteadfastMeta(invObj) {
      if (!invObj || !invObj.id) return;
      const copy = JSON.parse(JSON.stringify(invObj));
      if (rtdb) {
        try {
          await rtdb.ref('invoices/' + copy.id).set(copy);
        } catch (err) {
          console.warn('Steadfast meta Firebase save warning:', err);
        }
      }
      const idx = allSavedInvoices.findIndex(i => Number(i.id) === Number(copy.id));
      if (idx !== -1) allSavedInvoices[idx] = copy;
      else allSavedInvoices.unshift(copy);
      saveInvoicesToLocalStorage(allSavedInvoices);
      invUpdateCountsAndKPIs();
    }

    async function invRefreshCurrentSteadfastStatus() {
      if (!isInvoiceAlreadyBooked(currentInvState)) return;
      try {
        const res = await callSteadfastRelay({
          action: 'check_status',
          consignment_id: currentInvState.steadfastConsignmentId,
          invoice: currentInvState.steadfastInvoiceNo || currentInvState.invoiceNumber
        });
        currentInvState.steadfastStatus = res.delivery_status || currentInvState.steadfastStatus || 'in_review';
        if (res.consignment_id) currentInvState.steadfastConsignmentId = res.consignment_id;
        if (res.tracking_code) currentInvState.steadfastTrackingCode = res.tracking_code;
        await invPersistSteadfastMeta(currentInvState);
        invRenderSteadfastBanner();
        invRenderSavedTable();
        showToast(`📦 Steadfast Status: ${currentInvState.steadfastStatus.replace(/_/g, ' ')}`);
      } catch (err) {
        showToast('⚠️ Status refresh failed: ' + err.message, 'error');
      }
    }

    async function invSendSavedToSteadfast(id) {
      const inv = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (!inv) return;
      currentInvState = JSON.parse(JSON.stringify(inv));
      invInitForm(true);
      await invSendCurrentToSteadfast({ autoTriggered: false });
    }

    async function invRefreshSteadfastStatus(id) {
      const inv = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (!inv) return;
      try {
        const res = await callSteadfastRelay({
          action: 'check_status',
          consignment_id: inv.steadfastConsignmentId,
          invoice: inv.steadfastInvoiceNo || inv.invoiceNumber
        });
        inv.steadfastStatus = res.delivery_status || inv.steadfastStatus || 'in_review';
        if (res.consignment_id) inv.steadfastConsignmentId = res.consignment_id;
        if (res.tracking_code) inv.steadfastTrackingCode = res.tracking_code;
        inv.updatedAt = Date.now();
        if (Number(currentInvState.id) === Number(inv.id)) {
          currentInvState = JSON.parse(JSON.stringify(inv));
          invRenderSteadfastBanner();
        }
        await invPersistSteadfastMeta(inv);
        invRenderSavedTable();
        showToast(`📦 Invoice #${inv.invoiceNumber}: ${inv.steadfastStatus.replace(/_/g, ' ')}`);
      } catch (err) {
        showToast('⚠️ Status check failed: ' + err.message, 'error');
      }
    }

    async function invBulkRefreshSteadfastStatus() {
      const targets = allSavedInvoices.filter(inv => {
        if (!isInvoiceAlreadyBooked(inv)) return false;
        const st = String(inv.steadfastStatus || '').toLowerCase();
        return st !== 'delivered' && st !== 'cancelled';
      });
      if (!targets.length) {
        showToast('No active Steadfast parcels to refresh.');
        return;
      }

      const btns = [
        document.getElementById('btn-sf-bulk-refresh'),
        document.getElementById('btn-sf-ledger-refresh')
      ].filter(Boolean);
      const origHtmls = btns.map(b => b.innerHTML);
      btns.forEach(b => { b.disabled = true; });

      let updated = 0;
      let failed = 0;
      try {
        for (let i = 0; i < targets.length; i++) {
          const inv = targets[i];
          btns.forEach(b => {
            b.innerHTML = `<i class="fa-solid fa-spinner fa-spin" style="color: var(--accent-green);"></i> <span>Refreshing ${i + 1}/${targets.length}...</span>`;
          });
          try {
            const res = await callSteadfastRelay({
              action: 'check_status',
              consignment_id: inv.steadfastConsignmentId,
              invoice: inv.steadfastInvoiceNo || inv.invoiceNumber
            });
            inv.steadfastStatus = res.delivery_status || inv.steadfastStatus || 'in_review';
            if (res.consignment_id) inv.steadfastConsignmentId = res.consignment_id;
            if (res.tracking_code) inv.steadfastTrackingCode = res.tracking_code;
            inv.updatedAt = Date.now();
            if (Number(currentInvState.id) === Number(inv.id)) {
              currentInvState = JSON.parse(JSON.stringify(inv));
              invRenderSteadfastBanner();
            }
            await invPersistSteadfastMeta(inv);
            updated++;
          } catch (e) {
            failed++;
          }
        }
        invRenderSavedTable();
        showToast(`📦 Refreshed ${updated} parcel(s)${failed ? ` (${failed} failed)` : ''}!`, failed && !updated ? 'error' : 'success');
      } finally {
        btns.forEach((b, idx) => {
          b.disabled = false;
          b.innerHTML = origHtmls[idx];
        });
      }
    }

    function invRenderSteadfastCell(inv) {
      if (isInvoiceAlreadyBooked(inv)) {
        const cid = escapeHtml(String(inv.steadfastConsignmentId || '-'));
        const st = escapeHtml(String(inv.steadfastStatus || 'in_review').replace(/_/g, ' '));
        const trk = inv.steadfastTrackingCode ? `<div style="font-size:0.68rem;color:var(--text-dim);margin-top:2px;">Track: ${escapeHtml(inv.steadfastTrackingCode)}</div>` : '';
        return `
          <div style="display:inline-flex;flex-direction:column;align-items:center;gap:2px;">
            <div style="display:inline-flex;align-items:center;gap:4px;flex-wrap:wrap;justify-content:center;">
              <span class="sf-badge booked clickable" style="text-transform:capitalize;" onclick="invCopySavedSteadfastId(${inv.id})" title="Click to copy Parcel ID #${cid}">#${cid} &bull; ${st}</span>
              <button type="button" class="action-btn" style="width:24px;height:24px;font-size:0.7rem;" onclick="invCopySavedSteadfastId(${inv.id})" title="Copy Steadfast Parcel ID">
                <i class="fa-regular fa-copy"></i>
              </button>
              <button type="button" class="action-btn wa" style="width:24px;height:24px;font-size:0.74rem;" onclick="invShareSavedSteadfastWhatsApp(${inv.id})" title="Send Parcel ID to WhatsApp Group">
                <i class="fa-brands fa-whatsapp"></i>
              </button>
              <button type="button" class="action-btn" style="width:24px;height:24px;font-size:0.7rem;" onclick="invRefreshSteadfastStatus(${inv.id})" title="Refresh Steadfast Delivery Status">
                <i class="fa-solid fa-arrows-rotate"></i>
              </button>
            </div>
            ${trk}
          </div>
        `;
      }
      return `
        <button type="button" class="btn btn-steadfast btn-sm" style="padding: 4px 10px; font-size: 0.72rem;" onclick="invSendSavedToSteadfast(${inv.id})" title="Book Parcel in Steadfast">
          <i class="fa-solid fa-truck-fast"></i> Send Parcel
        </button>
      `;
    }

    function invExportSteadfastCSV() {
      const targets = allSavedInvoices.filter(i => !isInvoiceAlreadyBooked(i));
      const rows = targets.length > 0 ? targets : allSavedInvoices;
      if (rows.length === 0) {
        alert('No saved invoices available for Steadfast CSV export.');
        return;
      }
      let csv = '\uFEFFInvoice,Name,Address,Phone,Amount,Note\r\n';
      rows.forEach(inv => {
        const note = (inv.items || []).map(it => `${it.name} (${it.size}x${it.qty})`).join('; ');
        const phone = normalizeBDPhone(inv.customerPhone || '');
        const cod = Math.max(0, Math.round(Number(inv.dueAmount || 0)));
        csv += `"${(inv.invoiceNumber || '').replace(/"/g, '""')}","${(inv.customerName || '').replace(/"/g, '""')}","${(inv.customerAddress || '').replace(/"/g, '""')}","${phone}",${cod},"${note.replace(/"/g, '""')}"\r\n`;
      });
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Steadfast_Bulk_Parcels_${formatLocalDateISO(new Date())}.csv`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      showToast(`📥 Exported ${rows.length} parcel(s) in Steadfast Bulk CSV format`);
    }

    function openSteadfastSettingsModal() {
      const modal = document.getElementById('steadfast-settings-modal');
      const urlInp = document.getElementById('sf-relay-url-input');
      const saveChk = document.getElementById('sf-auto-save-toggle');
      const dlChk = document.getElementById('sf-auto-download-toggle');
      const codeBox = document.getElementById('sf-gs-code-box');
      const srcEl = document.getElementById('steadfast-relay-source');
      const adminActions = document.getElementById('sf-admin-actions-row');

      if (urlInp) {
        urlInp.value = steadfastSettings.relayUrl || DEFAULT_STEADFAST_RELAY_URL;
        urlInp.disabled = !activeIsSuperAdmin;
      }
      if (saveChk) {
        saveChk.checked = steadfastSettings.autoOnSave === undefined ? true : Boolean(steadfastSettings.autoOnSave);
        saveChk.disabled = !activeIsSuperAdmin;
      }
      if (dlChk) {
        dlChk.checked = steadfastSettings.autoOnDownload === undefined ? true : Boolean(steadfastSettings.autoOnDownload);
        dlChk.disabled = !activeIsSuperAdmin;
      }
      if (adminActions) {
        const saveBtn = document.getElementById('btn-sf-save-test');
        if (saveBtn) saveBtn.style.display = activeIsSuperAdmin ? 'inline-flex' : 'none';
      }
      if (codeBox && srcEl) {
        codeBox.value = srcEl.textContent.trim();
      }
      invUpdateSteadfastConnectionIndicators();
      if (modal) modal.classList.add('active');
    }

    function closeSteadfastSettingsModal() {
      const modal = document.getElementById('steadfast-settings-modal');
      if (modal) modal.classList.remove('active');
    }

    function copySteadfastRelayScript() {
      const srcEl = document.getElementById('steadfast-relay-source');
      const text = srcEl ? srcEl.textContent.trim() : '';
      if (!text) return;
      navigator.clipboard.writeText(text).then(() => {
        showToast('📋 Google Apps Script relay code copied!');
      }).catch(() => {
        const box = document.getElementById('sf-gs-code-box');
        if (box) { box.select(); document.execCommand('copy'); }
        showToast('📋 Relay code copied!');
      });
    }

    async function handleSaveSteadfastSettings(e) {
      e.preventDefault();
      if (!activeIsSuperAdmin) {
        return showToast('🔒 Only Super Admin can update Steadfast settings.', 'error');
      }
      const relayUrl = (document.getElementById('sf-relay-url-input')?.value || '').trim();
      const autoOnSave = Boolean(document.getElementById('sf-auto-save-toggle')?.checked);
      const autoOnDownload = Boolean(document.getElementById('sf-auto-download-toggle')?.checked);

      if (relayUrl && !relayUrl.startsWith('https://script.google.com/')) {
        return showToast('⚠️ Relay URL must start with https://script.google.com/', 'error');
      }

      const btn = document.getElementById('btn-sf-save-test');
      if (btn) btn.disabled = true;

      try {
        if (rtdb) {
          await rtdb.ref('settings/steadfast').set({
            relayUrl,
            autoOnSave,
            autoOnDownload,
            updatedBy: SUPER_ADMIN_EMAIL,
            updatedAt: Date.now()
          });
        }
        steadfastSettings = { relayUrl, autoOnSave, autoOnDownload };
        invSessionAutoSteadfast = null;
        invUpdateSteadfastConnectionIndicators();
        invRenderSteadfastBanner();

        if (relayUrl) {
          await testSteadfastConnection(relayUrl);
        } else {
          showToast('⚙️ Steadfast settings cleared');
        }
      } catch (err) {
        showToast('❌ Failed to save settings: ' + err.message, 'error');
      } finally {
        if (btn) btn.disabled = false;
      }
    }

    async function testSteadfastConnection(customUrl = null) {
      const balPill = document.getElementById('sf-modal-balance-pill');
      try {
        showToast('🔄 Testing Steadfast connection...');
        const res = await callSteadfastRelay({ action: 'test_connection' }, customUrl);
        if (balPill) {
          balPill.style.display = 'inline-flex';
          balPill.textContent = `Balance: ৳ ${formatBDT(res.balance || 0)}`;
        }
        showToast(`✅ Steadfast Connected! Merchant Balance: ৳ ${formatBDT(res.balance || 0)}`);
      } catch (err) {
        if (balPill) balPill.style.display = 'none';
        showToast('❌ Connection failed: ' + err.message, 'error');
      }
    }


    // ==========================================================================
    // THEME SWITCHER (DARK MODE <-> LIGHT / WHITE MODE)
    // ==========================================================================
    const THEME_STORAGE_KEY = 'offside_theme_v1';

    function applyTheme(theme, showFeedback = false) {
      const normalized = (theme === 'light') ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', normalized);

      const icon = document.getElementById('theme-toggle-icon');
      const btn = document.getElementById('theme-toggle-btn');
      if (icon && btn) {
        if (normalized === 'light') {
          icon.className = 'fa-solid fa-moon';
          btn.title = 'Switch to Dark Mode';
        } else {
          icon.className = 'fa-solid fa-sun';
          btn.title = 'Switch to Light Mode';
        }
      }

      try {
        localStorage.setItem(THEME_STORAGE_KEY, normalized);
      } catch (e) {}

      const authIcon = document.getElementById('auth-theme-toggle-icon');
      const authBtn = document.getElementById('auth-theme-toggle-btn');
      if (authIcon && authBtn) {
        if (normalized === 'light') {
          authIcon.className = 'fa-solid fa-moon';
          authBtn.title = 'Switch to Dark Mode';
        } else {
          authIcon.className = 'fa-solid fa-sun';
          authBtn.title = 'Switch to Light Mode';
        }
      }

      const popupIcon = document.getElementById('popup-theme-toggle-icon');
      const popupBtn = document.getElementById('popup-theme-toggle-btn');
      if (popupIcon && popupBtn) {
        if (normalized === 'light') {
          popupIcon.className = 'fa-solid fa-moon';
          popupBtn.title = 'Switch to Dark Mode';
        } else {
          popupIcon.className = 'fa-solid fa-sun';
          popupBtn.title = 'Switch to Light Mode';
        }
      }

      if (showFeedback && typeof showToast === 'function') {
        showToast(normalized === 'light'
          ? '☀️ Light Mode enabled!'
          : '🌙 Dark Mode enabled!');
      }
    }

    function toggleTheme() {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      applyTheme(current === 'light' ? 'dark' : 'light', true);
    }

    // ==========================================================================
    // SELECTIVE AMOUNT PRIVACY ("TAP TO VIEW BALANCE")
    // ==========================================================================
    let isAllAmountsVisible = true;

    function setPrivacyNavBadge(el, prefixLabel, amountStr) {
      if (!el) return;
      const realText = `${prefixLabel}: ৳ ${amountStr}`;
      el.dataset.realBadgeText = realText;
      el.dataset.maskedBadgeText = realText;
      el.textContent = realText;
    }

    function refreshAllPrivacyNavBadges() {
      ['nav-badge-cash-net', 'nav-badge-bkash-net', 'nav-badge-nagad-net'].forEach(id => {
        const el = document.getElementById(id);
        if (!el) return;
        if (el.dataset.realBadgeText) {
          el.textContent = el.dataset.realBadgeText;
        }
      });
    }

    function applyGlobalPrivacyState(visible, showFeedback = false) {
      isAllAmountsVisible = true;
      const shell = document.getElementById('app-protected-shell');
      if (shell) {
        shell.classList.remove('privacy-locked');
      }
      refreshAllPrivacyNavBadges();
    }

    function toggleAllAmountsVisibility() {
      applyGlobalPrivacyState(!isAllAmountsVisible, true);
    }

    function toggleKpiCardPrivacy(cardElem) {
      // Amount hidden option is disabled — amounts remain visible
      return;
    }

    function handleKpiKey(e, cardElem) {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        toggleKpiCardPrivacy(cardElem);
      }
    }



    // ==========================================================================
    // AUTHENTICATION, STRONG PASSWORD SECURITY & ADMIN APPROVAL ENGINE
    // ==========================================================================
    function isPermissionError(err) {
      if (!err) return false;
      const code = String(err.code || '').toLowerCase();
      const msg = String(err.message || '').toLowerCase();
      return code.includes('permission_denied') || msg.includes('permission_denied') || msg.includes('permission denied');
    }

    function detachAllBusinessListeners() {
      try {
        if (rtdb) {
          rtdb.ref('.info/connected').off();
          rtdb.ref('records').off();
          rtdb.ref('cashbook').off();
          rtdb.ref('expenses').off();
          rtdb.ref('partner_fund').off();
          rtdb.ref('partner_phones').off();
          rtdb.ref('invoices').off();
          rtdb.ref('settings/steadfast').off();
        }
        if (steadfastSettingsRef) {
          steadfastSettingsRef.off();
          steadfastSettingsRef = null;
        }
        if (pendingApprovalListenerRef) {
          pendingApprovalListenerRef.off();
          pendingApprovalListenerRef = null;
        }
        if (adminRequestsListenerRef) {
          adminRequestsListenerRef.off();
          adminRequestsListenerRef = null;
        }
        if (adminApprovedListenerRef) {
          adminApprovedListenerRef.off();
          adminApprovedListenerRef = null;
        }
      } catch (e) {
        console.warn('Listener cleanup warning:', e);
      }
    }

    function clearSensitiveBusinessState() {
      allRecords = [];
      allCashRecords = [];
      allExpenseRecords = [];
      allPartnerRecords = [];
      allSavedInvoices = [];
      steadfastSettings = {
        relayUrl: DEFAULT_STEADFAST_RELAY_URL,
        autoOnSave: true,
        autoOnDownload: true
      };
      invSessionAutoSteadfast = null;
      partnerPhoneNumbers = { 'Ifty': '', 'Ratul': '', 'Hasib': '', 'Tanjir': '' };
      adminPendingRequests = {};
      adminApprovedMembers = {};
      isCloudSynced = false;

      // Clear local business caches while preserving THEME_STORAGE_KEY
      const sensitiveKeys = [
        STORAGE_KEY,
        INIT_FLAG_KEY,
        CASH_STORAGE_KEY,
        EXPENSE_STORAGE_KEY,
        PARTNER_STORAGE_KEY,
        PARTNER_PHONES_KEY,
        INVOICE_STORAGE_KEY
      ];
      sensitiveKeys.forEach(k => {
        try { localStorage.removeItem(k); } catch (e) {}
      });

      if (dbInstance) {
        try {
          const tx = dbInstance.transaction("records", "readwrite");
          tx.objectStore("records").clear();
        } catch (e) {}
      }

      try {
        if (typeof refreshUI === 'function') refreshUI();
        if (typeof updateCashbookUI === 'function') updateCashbookUI();
        if (typeof updateExpenseUI === 'function') updateExpenseUI();
        if (typeof updatePartnerPhonesUI === 'function') updatePartnerPhonesUI();
        if (typeof updatePartnerUI === 'function') updatePartnerUI();
        if (typeof invUpdateCountsAndKPIs === 'function') invUpdateCountsAndKPIs();
      } catch (e) {}
    }

    // International Cinema Backdrop Video Engine (60fps Globe, Flight Arcs, Studio Beams & Bokeh)
    let authCinemaRafId = null;
    let currentAuthGateView = 'signin';

    function startAuthCinemaLoop() {
      const canvas = document.getElementById('auth-cinema-canvas');
      if (!canvas) return;
      if (authCinemaRafId !== null) return;

      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      let w = 0;
      let h = 0;
      const resize = () => {
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = window.innerWidth;
        h = window.innerHeight;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      };
      resize();
      window.addEventListener('resize', resize);

      // Ambient bokeh studio particles + international trade hubs
      const particles = Array.from({ length: 42 }, (_, i) => ({
        x: Math.random(),
        y: Math.random(),
        r: 1.5 + (i % 5) * 1.4,
        vx: (Math.random() - 0.5) * 0.00025,
        vy: -0.00012 - Math.random() * 0.00022,
        phase: Math.random() * Math.PI * 2,
        gold: i % 4 === 0
      }));

      const hubs = [
        { name: 'WEAR CONFIDENCE', lat: 0.38, lon: 0.0 },
        { name: 'WEAR OFFSIDE', lat: 0.34, lon: -1.25 },
        { name: 'OVERSIZED TEES', lat: 0.36, lon: 0.16 },
        { name: 'DROP SHOULDERS', lat: 0.22, lon: 0.96 },
        { name: 'OFFSIDE EXPORTS', lat: 0.20, lon: 1.58 },
        { name: 'PIQUE POLOS', lat: 0.02, lon: 1.81 },
        { name: 'ESTD 2026', lat: 0.31, lon: 2.44 }
      ];

      const routes = [
        [4, 0], [4, 3], [4, 5], [0, 1], [3, 2], [5, 6]
      ];

      let startTs = performance.now();

      const drawFrame = (now) => {
        const gate = document.getElementById('auth-gate-screen');
        if (!gate || gate.style.display === 'none') {
          authCinemaRafId = null;
          window.removeEventListener('resize', resize);
          return;
        }

        const t = (now - startTs) * 0.001;
        const isLight = document.documentElement.getAttribute('data-theme') === 'light';

        // 1. Cinema gradient sweep background
        const bgGrad = ctx.createLinearGradient(0, 0, w, h);
        if (isLight) {
          bgGrad.addColorStop(0, '#eef4ff');
          bgGrad.addColorStop(0.5, '#e2ecfb');
          bgGrad.addColorStop(1, '#dde6f5');
        } else {
          bgGrad.addColorStop(0, '#020612');
          bgGrad.addColorStop(0.55, '#07132c');
          bgGrad.addColorStop(1, '#030816');
        }
        ctx.fillStyle = bgGrad;
        ctx.fillRect(0, 0, w, h);

        // 2. Anamorphic diagonal studio light ribbons (cinema motion feel)
        ctx.save();
        for (let b = 0; b < 3; b++) {
          const drift = Math.sin(t * (0.28 + b * 0.11) + b * 2.1) * (w * 0.16);
          const bx = w * (0.25 + b * 0.28) + drift;
          const beam = ctx.createLinearGradient(bx - 160, 0, bx + 220, h);
          if (isLight) {
            beam.addColorStop(0, 'rgba(37, 99, 235, 0)');
            beam.addColorStop(0.5, b === 1 ? 'rgba(180, 83, 9, 0.09)' : 'rgba(37, 99, 235, 0.08)');
            beam.addColorStop(1, 'rgba(37, 99, 235, 0)');
          } else {
            beam.addColorStop(0, 'rgba(37, 99, 235, 0)');
            beam.addColorStop(0.5, b === 1 ? 'rgba(212, 175, 55, 0.09)' : 'rgba(56, 189, 248, 0.08)');
            beam.addColorStop(1, 'rgba(37, 99, 235, 0)');
          }
          ctx.fillStyle = beam;
          ctx.beginPath();
          ctx.moveTo(bx - 140, 0);
          ctx.lineTo(bx + 120, 0);
          ctx.lineTo(bx + 320, h);
          ctx.lineTo(bx - 20, h);
          ctx.closePath();
          ctx.fill();
        }
        ctx.restore();

        // 3. Rotating 3D Perspective Global Logistics Globe + Illuminated Export Arcs
        const cx = w * 0.5;
        const cy = h * 0.5;
        const radius = Math.min(w, h) * 0.44;
        const rot = t * 0.24;

        const project = (lat, lon) => {
          const aLon = lon + rot;
          const x3 = Math.cos(lat) * Math.sin(aLon);
          const y3 = -Math.sin(lat);
          const z3 = Math.cos(lat) * Math.cos(aLon);
          return {
            x: cx + x3 * radius,
            y: cy + y3 * radius * 0.92,
            z: z3
          };
        };

        // Globe latitude / longitude rings
        ctx.lineWidth = 1.1;
        for (let latIdx = -2; latIdx <= 2; latIdx++) {
          const lat = latIdx * 0.36;
          ctx.beginPath();
          for (let s = 0; s <= 48; s++) {
            const p = project(lat, (s / 48) * Math.PI * 2);
            if (s === 0) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
          ctx.strokeStyle = isLight ? 'rgba(37, 99, 235, 0.22)' : 'rgba(96, 165, 250, 0.24)';
          ctx.stroke();
        }
        for (let m = 0; m < 6; m++) {
          const lon = (m / 6) * Math.PI;
          ctx.beginPath();
          for (let s = 0; s <= 48; s++) {
            const p = project(((s / 48) - 0.5) * Math.PI, lon);
            if (s === 0) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
          ctx.strokeStyle = isLight ? 'rgba(37, 99, 235, 0.16)' : 'rgba(56, 189, 248, 0.18)';
          ctx.stroke();
        }

        // Trade flight arcs & pulsing global hub beacons
        const projectedHubs = hubs.map(hb => ({ ...hb, p: project(hb.lat, hb.lon) }));

        routes.forEach(([iA, iB], rIdx) => {
          const a = projectedHubs[iA].p;
          const b = projectedHubs[iB].p;
          if (a.z < -0.35 && b.z < -0.35) return;

          const midX = (a.x + b.x) * 0.5;
          const midY = (a.y + b.y) * 0.5 - 65;

          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.quadraticCurveTo(midX, midY, b.x, b.y);
          ctx.strokeStyle = isLight ? 'rgba(180, 83, 9, 0.42)' : 'rgba(212, 175, 55, 0.52)';
          ctx.lineWidth = 1.6;
          ctx.stroke();

          // Traveling courier pulse dot along route arc
          const u = (t * 0.35 + rIdx * 0.19) % 1;
          const inv = 1 - u;
          const px = inv * inv * a.x + 2 * inv * u * midX + u * u * b.x;
          const py = inv * inv * a.y + 2 * inv * u * midY + u * u * b.y;
          ctx.beginPath();
          ctx.arc(px, py, 2.8, 0, Math.PI * 2);
          ctx.fillStyle = isLight ? '#2563eb' : '#fde68a';
          ctx.fill();
        });

        projectedHubs.forEach(hb => {
          if (hb.p.z <= -0.1) return;
          const alpha = Math.min(1, (hb.p.z + 0.1) * 1.1);
          ctx.beginPath();
          ctx.arc(hb.p.x, hb.p.y, 3.2, 0, Math.PI * 2);
          ctx.fillStyle = isLight ? `rgba(37, 99, 235, ${alpha})` : `rgba(56, 189, 248, ${alpha})`;
          ctx.fill();

          ctx.font = '600 10px Outfit, sans-serif';
          ctx.fillStyle = isLight ? `rgba(15, 23, 42, ${alpha * 0.55})` : `rgba(226, 232, 240, ${alpha * 0.55})`;
          ctx.fillText(hb.name, hb.p.x + 7, hb.p.y + 3);
        });

        // 4. Floating out-of-focus bokeh embers
        particles.forEach(pt => {
          pt.x = (pt.x + pt.vx + 1) % 1;
          pt.y = (pt.y + pt.vy + 1) % 1;
          const x = pt.x * w;
          const y = pt.y * h;
          const pulse = 0.35 + 0.45 * Math.sin(t * 1.4 + pt.phase);
          ctx.beginPath();
          ctx.arc(x, y, pt.r, 0, Math.PI * 2);
          if (pt.gold) {
            ctx.fillStyle = isLight ? `rgba(180, 83, 9, ${pulse * 0.45})` : `rgba(251, 191, 36, ${pulse * 0.55})`;
          } else {
            ctx.fillStyle = isLight ? `rgba(37, 99, 235, ${pulse * 0.38})` : `rgba(96, 165, 250, ${pulse * 0.45})`;
          }
          ctx.fill();
        });

        authCinemaRafId = requestAnimationFrame(drawFrame);
      };

      authCinemaRafId = requestAnimationFrame(drawFrame);
    }

    function stopAuthCinemaLoop() {
      if (authCinemaRafId !== null) {
        cancelAnimationFrame(authCinemaRafId);
        authCinemaRafId = null;
      }
    }

    function openAuthPopup(view = 'signin') {
      const overlay = document.getElementById('auth-popup-overlay');
      if (overlay) overlay.classList.add('active');
      if (view) switchAuthView(view);
    }

    function closeAuthPopup() {
      if (currentAuthGateView === 'verify' || currentAuthGateView === 'pending') return;
      const overlay = document.getElementById('auth-popup-overlay');
      if (overlay) overlay.classList.remove('active');
    }

    function handleAuthBackdropClick(e) {
      if (e.target && e.target.id === 'auth-popup-overlay') {
        closeAuthPopup();
      }
    }

    function lockToAuthScreen(view = 'signin') {
      activeUnlockedUid = null;
      activeIsSuperAdmin = false;
      detachAllBusinessListeners();
      clearSensitiveBusinessState();

      const loading = document.getElementById('auth-loading-overlay');
      const shell = document.getElementById('app-protected-shell');
      const gate = document.getElementById('auth-gate-screen');
      const teamModal = document.getElementById('team-access-modal');
      if (teamModal) teamModal.classList.remove('active');
      const sfModal = document.getElementById('steadfast-settings-modal');
      if (sfModal) sfModal.classList.remove('active');
      applyGlobalPrivacyState(true, false);
      if (loading) loading.style.display = 'none';
      if (shell) shell.style.display = 'none';
      if (gate) gate.style.display = 'flex';

      openAuthPopup(view);
      startAuthCinemaLoop();
    }

    function handleRealtimePermissionError(err) {
      if (!isPermissionError(err)) return;
      if (!activeUnlockedUid) return;
      showToast('🔒 Session access changed or expired. Re-checking authorization...', 'error');
      const curUser = fbAuth ? fbAuth.currentUser : null;
      handleAuthState(curUser);
    }

    function showAuthAlert(msg, type = 'info') {
      const box = document.getElementById('auth-alert-box');
      const text = document.getElementById('auth-alert-text');
      const icon = document.getElementById('auth-alert-icon');
      if (!box || !text || !icon) return;
      box.className = `auth-alert show ${type}`;
      text.textContent = msg;
      if (type === 'error') icon.className = 'fa-solid fa-triangle-exclamation';
      else if (type === 'success') icon.className = 'fa-solid fa-circle-check';
      else icon.className = 'fa-solid fa-circle-info';
    }

    function clearAuthAlert() {
      const box = document.getElementById('auth-alert-box');
      if (box) box.className = 'auth-alert';
    }

    function switchAuthView(view) {
      currentAuthGateView = view;
      const closeBtn = document.getElementById('auth-popup-close-btn');
      if (closeBtn) {
        closeBtn.style.display = (view === 'verify' || view === 'pending') ? 'none' : 'inline-flex';
      }
      clearAuthAlert();
      const panels = ['signin', 'signup', 'forgot', 'verify', 'pending'];
      panels.forEach(p => {
        const el = document.getElementById(`auth-panel-${p}`);
        if (el) el.style.display = (p === view) ? 'block' : 'none';
      });

      const modeTabs = document.getElementById('auth-mode-tabs');
      if (modeTabs) {
        modeTabs.style.display = (view === 'signin' || view === 'signup') ? 'grid' : 'none';
      }
      const tabSignIn = document.getElementById('auth-tab-signin');
      const tabSignUp = document.getElementById('auth-tab-signup');
      if (tabSignIn) tabSignIn.classList.toggle('active', view === 'signin');
      if (tabSignUp) tabSignUp.classList.toggle('active', view === 'signup');
    }

    function togglePasswordVisibility(inputId, btn) {
      const inp = document.getElementById(inputId);
      if (!inp) return;
      const isPwd = inp.type === 'password';
      inp.type = isPwd ? 'text' : 'password';
      if (btn) {
        btn.innerHTML = isPwd ? '<i class="fa-regular fa-eye-slash"></i>' : '<i class="fa-regular fa-eye"></i>';
      }
    }

    function checkPasswordRules(pwd) {
      return {
        len: pwd.length >= 8,
        upper: /[A-Z]/.test(pwd),
        lower: /[a-z]/.test(pwd),
        digit: /[0-9]/.test(pwd),
        special: /[^A-Za-z0-9]/.test(pwd)
      };
    }

    function evaluateSignupPassword() {
      const pwd = document.getElementById('signup-password')?.value || '';
      const conf = document.getElementById('signup-confirm')?.value || '';
      const r = checkPasswordRules(pwd);

      const updateRule = (id, passed, label) => {
        const el = document.getElementById(id);
        if (!el) return;
        el.classList.toggle('valid', passed);
        el.classList.toggle('invalid', !passed);
        el.innerHTML = `${passed ? '<i class="fa-solid fa-circle-check"></i>' : '<i class="fa-regular fa-circle"></i>'} ${label}`;
      };

      updateRule('rule-len', r.len, '8+ Characters');
      updateRule('rule-upper', r.upper, 'Uppercase (A-Z)');
      updateRule('rule-lower', r.lower, 'Lowercase (a-z)');
      updateRule('rule-digit', r.digit, 'Number (0-9)');
      updateRule('rule-special', r.special, 'Special Character (!@#$%^&*)');

      const score = [r.len, r.upper, r.lower, r.digit, r.special].filter(Boolean).length;
      const bar = document.getElementById('pwd-strength-bar');
      const lbl = document.getElementById('pwd-strength-label');
      if (bar && lbl) {
        const pct = (score / 5) * 100;
        bar.style.width = `${pct}%`;
        if (pwd.length === 0) {
          bar.style.width = '0%';
          lbl.textContent = 'Enter password';
          lbl.style.color = 'var(--text-muted)';
        } else if (score <= 2) {
          bar.style.background = '#ef4444';
          lbl.textContent = 'Weak';
          lbl.style.color = '#f87171';
        } else if (score === 3) {
          bar.style.background = '#f59e0b';
          lbl.textContent = 'Fair';
          lbl.style.color = '#fbbf24';
        } else if (score === 4) {
          bar.style.background = '#3b82f6';
          lbl.textContent = 'Good';
          lbl.style.color = '#60a5fa';
        } else {
          bar.style.background = '#10b981';
          lbl.textContent = 'Strong';
          lbl.style.color = '#34d399';
        }
      }

      const matchHint = document.getElementById('pwd-match-hint');
      if (matchHint) {
        if (!conf) {
          matchHint.textContent = '';
        } else if (pwd === conf) {
          matchHint.innerHTML = '<span style="color: var(--accent-green);"><i class="fa-solid fa-check"></i> Passwords match</span>';
        } else {
          matchHint.innerHTML = '<span style="color: var(--accent-red);"><i class="fa-solid fa-xmark"></i> Passwords do not match</span>';
        }
      }

      return score === 5 && (conf === '' || pwd === conf);
    }

    function friendlyAuthError(err) {
      const code = String(err?.code || '');
      if (code === 'auth/invalid-email') return 'Please enter a valid email address.';
      if (code === 'auth/user-not-found' || code === 'auth/wrong-password' || code === 'auth/invalid-login-credentials') {
        return 'Incorrect email or password. Please check your credentials and try again.';
      }
      if (code === 'auth/email-already-in-use') return 'An account with this email already exists. Try signing in instead.';
      if (code === 'auth/weak-password') return 'Password is too weak. Follow all 5 strong password rules.';
      if (code === 'auth/too-many-requests') return 'Too many attempts. Please wait a few minutes and try again.';
      if (code === 'auth/popup-closed-by-user') return 'Google Sign-In popup was closed before completing.';
      if (code === 'auth/network-request-failed') return 'Network error. Please check your internet connection.';
      return err?.message || 'Authentication error occurred. Please try again.';
    }

    async function handleSignInSubmit(e) {
      e.preventDefault();
      clearAuthAlert();
      if (!fbAuth) return showAuthAlert('Firebase Auth failed to initialize.', 'error');

      const email = document.getElementById('login-email').value.trim();
      const pwd = document.getElementById('login-password').value;
      const btn = document.getElementById('btn-auth-signin');
      if (btn) btn.disabled = true;

      try {
        await fbAuth.signInWithEmailAndPassword(email, pwd);
        showToast('🔐 Signed in! Verifying team authorization...');
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      } finally {
        if (btn) btn.disabled = false;
      }
    }

    async function handleSignUpSubmit(e) {
      e.preventDefault();
      clearAuthAlert();
      if (!fbAuth) return showAuthAlert('Firebase Auth failed to initialize.', 'error');

      const name = document.getElementById('signup-name').value.trim();
      const phone = document.getElementById('signup-phone').value.trim();
      const email = document.getElementById('signup-email').value.trim();
      const pwd = document.getElementById('signup-password').value;
      const conf = document.getElementById('signup-confirm').value;

      if (!name || !phone || !email) {
        return showAuthAlert('Please fill in your Full Name, Phone Number, and Email.', 'error');
      }

      const rules = checkPasswordRules(pwd);
      const passedAll = rules.len && rules.upper && rules.lower && rules.digit && rules.special;
      if (!passedAll) {
        evaluateSignupPassword();
        return showAuthAlert('Password must be 8+ characters with uppercase, lowercase, number, and special character.', 'error');
      }
      if (pwd !== conf) {
        evaluateSignupPassword();
        return showAuthAlert('Password and Confirm Password do not match.', 'error');
      }

      const btn = document.getElementById('btn-auth-signup');
      if (btn) btn.disabled = true;

      try {
        const cred = await fbAuth.createUserWithEmailAndPassword(email, pwd);
        const user = cred.user;
        try {
          await user.updateProfile({ displayName: name });
        } catch (profileErr) {}

        if (rtdb) {
          try {
            await rtdb.ref('auth_requests/' + user.uid).set({
              uid: user.uid,
              name: name,
              phone: phone,
              email: (user.email || email).toLowerCase(),
              status: 'pending',
              provider: 'password',
              createdAt: Date.now()
            });
          } catch (reqErr) {
            console.warn('Auth request write warning:', reqErr);
          }
        }

        try {
          await user.sendEmailVerification();
        } catch (verErr) {
          console.warn('Send email verification warning:', verErr);
        }

        showToast('📧 Account created! Verification email sent.');
        handleAuthState(user);
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      } finally {
        if (btn) btn.disabled = false;
      }
    }

    async function handleGoogleSignIn() {
      clearAuthAlert();
      if (!fbAuth) return showAuthAlert('Firebase Auth failed to initialize.', 'error');

      try {
        const provider = new firebase.auth.GoogleAuthProvider();
        provider.setCustomParameters({ prompt: 'select_account' });
        await fbAuth.signInWithPopup(provider);
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      }
    }

    async function handleForgotPasswordSubmit(e) {
      e.preventDefault();
      clearAuthAlert();
      if (!fbAuth) return showAuthAlert('Firebase Auth failed to initialize.', 'error');

      const email = document.getElementById('forgot-email').value.trim();
      const btn = document.getElementById('btn-auth-forgot');
      if (btn) btn.disabled = true;

      try {
        await fbAuth.sendPasswordResetEmail(email);
        showAuthAlert('Password reset link sent! Check your email Inbox or Spam folder.', 'success');
        showToast('📧 Password reset email sent!');
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      } finally {
        if (btn) btn.disabled = false;
      }
    }

    async function checkEmailVerificationNow() {
      const user = fbAuth ? fbAuth.currentUser : null;
      if (!user) return lockToAuthScreen('signin');
      try {
        await user.reload();
        const refreshed = fbAuth.currentUser;
        if (refreshed && refreshed.emailVerified) {
          await refreshed.getIdToken(true);
          showToast('✅ Email verified! Checking member approval...');
          handleAuthState(refreshed);
        } else {
          showAuthAlert('Email is still unverified. Click the link in your inbox or spam folder first.', 'error');
        }
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      }
    }

    async function resendVerificationEmail() {
      const user = fbAuth ? fbAuth.currentUser : null;
      if (!user) return;
      try {
        await user.sendEmailVerification();
        showAuthAlert('Verification link re-sent! Please check your Inbox and Spam folder.', 'success');
        showToast('📧 Verification link resent');
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      }
    }

    async function refreshApprovalStatusNow() {
      const user = fbAuth ? fbAuth.currentUser : null;
      if (!user) return lockToAuthScreen('signin');
      try {
        await user.reload();
        await user.getIdToken(true);
        handleAuthState(fbAuth.currentUser);
      } catch (err) {
        showAuthAlert(friendlyAuthError(err), 'error');
      }
    }

    async function handleSignOut() {
      try {
        if (fbAuth) await fbAuth.signOut();
      } catch (e) {
        console.warn('Sign out warning:', e);
      }
      lockToAuthScreen('signin');
      showToast('🔒 Signed out and locked securely');
    }

    async function ensurePendingRequestExists(user) {
      if (!rtdb || !user) return;
      try {
        const ref = rtdb.ref('auth_requests/' + user.uid);
        const snap = await ref.once('value');
        if (!snap.exists()) {
          const providerId = (user.providerData && user.providerData[0] && user.providerData[0].providerId) || 'google.com';
          await ref.set({
            uid: user.uid,
            name: user.displayName || (user.email ? user.email.split('@')[0] : 'Team Member'),
            phone: user.phoneNumber || 'Google Sign-In',
            email: (user.email || '').toLowerCase(),
            status: 'pending',
            provider: providerId,
            createdAt: Date.now()
          });
        }
      } catch (err) {
        console.warn('Pending request ensure error:', err);
      }
    }

    async function handleAuthState(user) {
      const loading = document.getElementById('auth-loading-overlay');
      if (!user) {
        lockToAuthScreen('signin');
        return;
      }

      const emailLower = (user.email || '').trim().toLowerCase();
      const isAdmin = (emailLower === SUPER_ADMIN_EMAIL);

      if (!user.emailVerified) {
        lockToAuthScreen('verify');
        const elEmail = document.getElementById('verify-email-display');
        if (elEmail) elEmail.textContent = user.email || '';
        return;
      }

      let isApproved = isAdmin;
      if (!isAdmin && rtdb) {
        try {
          const snap = await rtdb.ref('approved_members/' + user.uid + '/approved').once('value');
          isApproved = (snap.val() === true);
        } catch (err) {
          console.warn('Approval lookup error:', err);
          isApproved = false;
        }
      }

      if (!isApproved) {
        lockToAuthScreen('pending');
        const elPend = document.getElementById('pending-email-display');
        if (elPend) elPend.textContent = user.email || '';
        await ensurePendingRequestExists(user);

        // Live watcher so if Admin approves in real time, member unlocks immediately
        if (rtdb) {
          if (pendingApprovalListenerRef) pendingApprovalListenerRef.off();
          pendingApprovalListenerRef = rtdb.ref('approved_members/' + user.uid + '/approved');
          pendingApprovalListenerRef.on('value', (snap) => {
            if (snap.val() === true) {
              showToast('🎉 Access approved by Super Admin! Unlocking portal...');
              handleAuthState(fbAuth.currentUser);
            }
          });
        }
        return;
      }

      if (loading) loading.style.display = 'none';
      unlockProtectedDashboard(user, isAdmin);
    }

    function unlockProtectedDashboard(user, isAdmin) {
      const displayName = user.displayName || (user.email ? user.email.split('@')[0] : 'Member');

      const userChip = document.getElementById('header-user-chip');
      const avatar = document.getElementById('header-user-avatar');
      const nameEl = document.getElementById('header-user-name');
      const roleEl = document.getElementById('header-user-role');
      const teamBtn = document.getElementById('btn-team-access');

      if (userChip) userChip.style.display = 'inline-flex';
      if (avatar) avatar.textContent = (displayName[0] || 'M').toUpperCase();
      if (nameEl) nameEl.textContent = displayName;
      if (roleEl) roleEl.style.display = isAdmin ? 'inline-block' : 'none';
      if (teamBtn) teamBtn.style.display = isAdmin ? 'inline-flex' : 'none';

      const gate = document.getElementById('auth-gate-screen');
      const shell = document.getElementById('app-protected-shell');
      if (gate) gate.style.display = 'none';
      stopAuthCinemaLoop();
      if (shell) shell.style.display = 'block';

      if (activeUnlockedUid === user.uid) {
        return;
      }

      detachAllBusinessListeners();
      activeUnlockedUid = user.uid;
      activeIsSuperAdmin = isAdmin;

      initStorageEngine();
      initCashbookRealtime();
      initExpenseRealtime();
      initPartnerRealtime();
      initInvoiceRealtime();
      initSteadfastSettingsRealtime();
      if (typeof initProfitAndActivityRealtime === 'function') {
        initProfitAndActivityRealtime();
      }

      if (isAdmin) {
        initAdminTeamListeners();
      }
    }

    function initAdminTeamListeners() {
      if (!rtdb || !activeIsSuperAdmin) return;

      adminRequestsListenerRef = rtdb.ref('auth_requests');
      adminRequestsListenerRef.on('value', (snap) => {
        adminPendingRequests = snap.val() || {};
        renderTeamAccessLists();
      }, (err) => console.warn('Admin requests listener error:', err));

      adminApprovedListenerRef = rtdb.ref('approved_members');
      adminApprovedListenerRef.on('value', (snap) => {
        adminApprovedMembers = snap.val() || {};
        renderTeamAccessLists();
      }, (err) => console.warn('Admin approved listener error:', err));
    }

    function openTeamAccessModal() {
      if (!activeIsSuperAdmin) return;
      renderTeamAccessLists();
      const modal = document.getElementById('team-access-modal');
      if (modal) modal.classList.add('active');
    }

    function closeTeamAccessModal() {
      const modal = document.getElementById('team-access-modal');
      if (modal) modal.classList.remove('active');
    }

    function renderTeamAccessLists() {
      const pendingContainer = document.getElementById('admin-pending-list');
      const approvedContainer = document.getElementById('admin-approved-list');
      const headerBadge = document.getElementById('admin-pending-badge');
      const pendingLabel = document.getElementById('team-pending-count-label');
      const approvedLabel = document.getElementById('team-approved-count-label');

      const requestsList = Object.entries(adminPendingRequests || {}).map(([uid, val]) => ({ uid, ...(val || {}) }));
      const pendingItems = requestsList.filter(req => {
        const isAlreadyApproved = adminApprovedMembers && adminApprovedMembers[req.uid] && adminApprovedMembers[req.uid].approved === true;
        return !isAlreadyApproved && (req.status === 'pending' || !req.status);
      }).sort((a, b) => Number(b.createdAt || 0) - Number(a.createdAt || 0));

      const approvedItems = Object.entries(adminApprovedMembers || {})
        .filter(([, val]) => val && val.approved === true)
        .map(([uid, val]) => ({ uid, ...val }));

      if (headerBadge) {
        headerBadge.textContent = pendingItems.length;
        headerBadge.style.display = pendingItems.length > 0 ? 'inline-flex' : 'none';
      }
      if (pendingLabel) pendingLabel.textContent = `${pendingItems.length} pending`;
      if (approvedLabel) approvedLabel.textContent = `${approvedItems.length + 1} active`;

      if (pendingContainer) {
        if (pendingItems.length === 0) {
          pendingContainer.innerHTML = '<div class="team-empty-note">No pending member requests right now.</div>';
        } else {
          pendingContainer.innerHTML = pendingItems.map(item => {
            const safeUid = escapeHtml(item.uid);
            const safeName = escapeHtml(item.name || 'Unnamed User');
            const safeEmail = escapeHtml(item.email || '-');
            const safePhone = escapeHtml(item.phone || 'Not provided');
            const dateText = item.createdAt ? new Date(item.createdAt).toLocaleString('en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' }) : '';
            return `
              <div class="team-member-item">
                <div class="team-member-info">
                  <div class="team-member-name">
                    <span>${safeName}</span>
                    <span class="header-role-tag" style="background: rgba(245, 158, 11, 0.14); color: var(--accent-amber); border-color: rgba(245, 158, 11, 0.35);">Pending</span>
                  </div>
                  <div class="team-member-meta">
                    <i class="fa-regular fa-envelope"></i> ${safeEmail} &bull; <i class="fa-solid fa-phone"></i> ${safePhone} ${dateText ? '&bull; ' + escapeHtml(dateText) : ''}
                  </div>
                </div>
                <div style="display: flex; gap: 8px;">
                  <button type="button" class="btn btn-success btn-sm" onclick="approveMemberRequest('${safeUid}')">
                    <i class="fa-solid fa-check"></i> Approve
                  </button>
                  <button type="button" class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.45); color: var(--accent-red);" onclick="rejectMemberRequest('${safeUid}')">
                    <i class="fa-solid fa-xmark"></i> Reject
                  </button>
                </div>
              </div>
            `;
          }).join('');
        }
      }

      if (approvedContainer) {
        const ownerCard = `
          <div class="team-member-item">
            <div class="team-member-info">
              <div class="team-member-name">
                <span>Robayet (Owner)</span>
                <span class="header-role-tag">Super Admin</span>
              </div>
              <div class="team-member-meta">${escapeHtml(SUPER_ADMIN_EMAIL)}</div>
            </div>
            <span style="font-size: 0.78rem; color: var(--accent-green); font-weight: 700;"><i class="fa-solid fa-lock"></i> Permanent Access</span>
          </div>
        `;
        const memberCards = approvedItems.map(m => {
          const safeUid = escapeHtml(m.uid);
          const safeName = escapeHtml(m.name || 'Team Member');
          const safeEmail = escapeHtml(m.email || '-');
          const safePhone = escapeHtml(m.phone || '');
          return `
            <div class="team-member-item">
              <div class="team-member-info">
                <div class="team-member-name">
                  <span>${safeName}</span>
                  <span class="header-role-tag" style="background: rgba(16, 185, 129, 0.14); color: var(--accent-green); border-color: rgba(16, 185, 129, 0.35);">Approved</span>
                </div>
                <div class="team-member-meta">${safeEmail}${safePhone ? ' &bull; ' + safePhone : ''}</div>
              </div>
              <button type="button" class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.45); color: var(--accent-red);" onclick="revokeMemberAccess('${safeUid}')">
                <i class="fa-solid fa-ban"></i> Revoke
              </button>
            </div>
          `;
        }).join('');
        approvedContainer.innerHTML = ownerCard + memberCards;
      }
    }

    async function approveMemberRequest(uid) {
      if (!activeIsSuperAdmin || !rtdb || !uid) return;
      const req = (adminPendingRequests && adminPendingRequests[uid]) || {};
      try {
        await rtdb.ref('approved_members/' + uid).set({
          approved: true,
          uid: uid,
          name: req.name || 'Team Member',
          email: req.email || '',
          phone: req.phone || '',
          approvedAt: Date.now(),
          approvedBy: SUPER_ADMIN_EMAIL
        });
        await rtdb.ref('auth_requests/' + uid + '/status').set('approved');
        showToast(`✅ Approved access for ${req.name || req.email || uid}!`);
      } catch (err) {
        showToast('⚠️ Failed to approve member: ' + err.message, 'error');
      }
    }

    async function rejectMemberRequest(uid) {
      if (!activeIsSuperAdmin || !rtdb || !uid) return;
      if (!confirm('Reject this user\'s access request?')) return;
      try {
        await rtdb.ref('auth_requests/' + uid + '/status').set('rejected');
        await rtdb.ref('approved_members/' + uid).remove();
        showToast('🗑️ Access request rejected');
      } catch (err) {
        showToast('⚠️ Failed to reject request: ' + err.message, 'error');
      }
    }

    async function revokeMemberAccess(uid) {
      if (!activeIsSuperAdmin || !rtdb || !uid) return;
      const m = (adminApprovedMembers && adminApprovedMembers[uid]) || {};
      if (!confirm(`Revoke portal access for ${m.email || m.name || uid}?`)) return;
      try {
        await rtdb.ref('approved_members/' + uid).remove();
        if (adminPendingRequests && adminPendingRequests[uid]) {
          await rtdb.ref('auth_requests/' + uid + '/status').set('revoked');
        }
        showToast('🔒 Member access revoked');
      } catch (err) {
        showToast('⚠️ Failed to revoke access: ' + err.message, 'error');
      }
    }

    // Initialize theme + Firebase Auth Security Gate on DOMContentLoaded
    window.addEventListener('DOMContentLoaded', () => {
      const savedTheme = (() => {
        try { return localStorage.getItem(THEME_STORAGE_KEY); } catch (e) { return 'dark'; }
      })();
      applyTheme(savedTheme || 'dark', false);
      applyGlobalPrivacyState(true, false);

      if (fbAuth) {
        fbAuth.onAuthStateChanged((user) => {
          handleAuthState(user);
        });
      } else {
        lockToAuthScreen('signin');
        showAuthAlert('Authentication service failed to load. Please refresh the page.', 'error');
      }
    });

    // ==========================================================================
    // 1. LIVE BANGLADESH TIME & DATE (Asia/Dhaka)
    // ==========================================================================
    function getBDTodayISO() {
      const parts = new Intl.DateTimeFormat('en-CA', {
        timeZone: 'Asia/Dhaka',
        year: 'numeric',
        month: '2-digit',
        day: '2-digit'
      }).formatToParts(new Date());
      const y = parts.find(p => p.type === 'year').value;
      const m = parts.find(p => p.type === 'month').value;
      const d = parts.find(p => p.type === 'day').value;
      return `${y}-${m}-${d}`;
    }

    function getBDCurrentMonth() {
      return getBDTodayISO().slice(0, 7);
    }

    function startBangladeshClock() {
      const dateEl = document.getElementById('bd-date-display');
      const timeEl = document.getElementById('bd-time-display');
      if (!dateEl || !timeEl) return;

      const update = () => {
        const now = new Date();
        dateEl.textContent = new Intl.DateTimeFormat('en-US', {
          timeZone: 'Asia/Dhaka',
          weekday: 'long',
          day: '2-digit',
          month: 'short',
          year: 'numeric'
        }).format(now);
        timeEl.textContent = new Intl.DateTimeFormat('en-US', {
          timeZone: 'Asia/Dhaka',
          hour: '2-digit',
          minute: '2-digit',
          second: '2-digit',
          hour12: true
        }).format(now) + ' BST';
      };
      update();
      setInterval(update, 1000);
    }
    startBangladeshClock();

    // ==========================================================================
    // 2. CUSTOMER LEDGER: QUICK ADD NEW SALE TO TOTAL BILL
    // ==========================================================================
    async function quickAddSale(recordId) {
      const rec = allRecords.find(r => r.id === recordId);
      if (!rec) return;
      const input = prompt(`Add new sale amount (৳) for ${rec.client_name}:\nCurrent Total Bill: ৳ ${formatBDT(rec.total_bill || 0)}`);
      if (input === null) return;
      const addAmt = parseFloat(input);
      if (isNaN(addAmt) || addAmt <= 0) {
        showToast('Please enter a valid positive sale amount.', 'error');
        return;
      }
      const prevBill = parseFloat(rec.total_bill || 0);
      const history = Array.isArray(rec.bill_history) && rec.bill_history.length > 0
        ? rec.bill_history.slice()
        : (prevBill > 0 ? [prevBill] : []);
      history.push(addAmt);

      const newBill = prevBill + addAmt;
      const rcvd = parseFloat(rec.amount_received || 0);
      const updated = {
        ...rec,
        total_bill: newBill,
        bill_history: history,
        receivable_due: newBill - rcvd,
        status: computeStatus(newBill, rcvd)
      };
      await saveRecord(updated);
      logActivity('Sale Added', rec.client_name, `Added ৳ ${formatBDT(addAmt)} (Total: ৳ ${formatBDT(newBill)})`);
      showToast(`Added ৳ ${formatBDT(addAmt)} (${history.map(v => formatBDT(v)).join(' + ')} = ৳ ${formatBDT(newBill)})`, 'success');
    }

    async function editBillHistoryItem(recordId, itemIndex) {
      const rec = allRecords.find(r => r.id === recordId);
      if (!rec || !Array.isArray(rec.bill_history) || itemIndex < 0 || itemIndex >= rec.bill_history.length) return;

      const currentVal = parseFloat(rec.bill_history[itemIndex] || 0);
      const input = prompt(
        `Edit sale entry #${itemIndex + 1} for ${rec.client_name}:\n(Enter 0 to remove this entry)`,
        String(currentVal)
      );
      if (input === null) return;

      const newVal = parseFloat(input.trim());
      if (isNaN(newVal) || newVal < 0) {
        showToast('Please enter a valid amount (0 or greater).', 'error');
        return;
      }

      const history = rec.bill_history.slice();
      if (newVal === 0) {
        if (history.length <= 1) {
          showToast('Cannot remove the only remaining bill entry.', 'error');
          return;
        }
        history.splice(itemIndex, 1);
      } else {
        history[itemIndex] = newVal;
      }

      const newBill = history.reduce((sum, v) => sum + parseFloat(v || 0), 0);
      const rcvd = parseFloat(rec.amount_received || 0);
      const updated = {
        ...rec,
        total_bill: newBill,
        bill_history: history,
        receivable_due: newBill - rcvd,
        status: computeStatus(newBill, rcvd)
      };
      await saveRecord(updated);
      logActivity('Edited Bill', rec.client_name, `Entry #${itemIndex + 1}: ৳ ${formatBDT(currentVal)} → ৳ ${formatBDT(newVal)} (Total: ৳ ${formatBDT(newBill)})`);
      showToast(`Updated bill: ${history.map(v => formatBDT(v)).join(' + ')} = ৳ ${formatBDT(newBill)}`, 'success');
    }

    async function editPaymentHistoryItem(recordId, itemIndex) {
      const rec = allRecords.find(r => r.id === recordId);
      if (!rec || !Array.isArray(rec.payment_history) || itemIndex < 0 || itemIndex >= rec.payment_history.length) return;

      const item = rec.payment_history[itemIndex];
      const currentVal = typeof item === 'object' && item !== null ? parseFloat(item.amount || 0) : parseFloat(item || 0);
      const dateInfo = (typeof item === 'object' && item !== null && item.date) ? ` (${formatDateDisplay(item.date)})` : '';
      const input = prompt(
        `Edit received payment #${itemIndex + 1}${dateInfo} for ${rec.client_name}:\n(Enter 0 to remove this payment entry)`,
        String(currentVal)
      );
      if (input === null) return;

      const newVal = parseFloat(input.trim());
      if (isNaN(newVal) || newVal < 0) {
        showToast('Please enter a valid amount (0 or greater).', 'error');
        return;
      }

      const history = rec.payment_history.slice();
      if (newVal === 0) {
        history.splice(itemIndex, 1);
      } else if (typeof item === 'object' && item !== null) {
        history[itemIndex] = { ...item, amount: newVal };
      } else {
        history[itemIndex] = { amount: newVal, date: rec.date || getBDTodayISO(), method: rec.payment_method || '' };
      }

      const newRcvd = history.reduce((sum, p) => sum + parseFloat(typeof p === 'object' && p !== null ? (p.amount || 0) : (p || 0)), 0);
      const bill = parseFloat(rec.total_bill || 0);
      const updated = {
        ...rec,
        amount_received: newRcvd,
        payment_history: history,
        receivable_due: bill - newRcvd,
        status: computeStatus(bill, newRcvd)
      };
      await saveRecord(updated);
      if (typeof logActivity === 'function') {
        logActivity('Edited Payment', rec.client_name, `Payment #${itemIndex + 1}: ৳ ${formatBDT(currentVal)} → ৳ ${formatBDT(newVal)} (Received: ৳ ${formatBDT(newRcvd)})`);
      }
      showToast(`Updated received: ${history.map(p => formatBDT(typeof p === 'object' ? p.amount : p)).join(' + ')} = ৳ ${formatBDT(newRcvd)}`, 'success');
    }

    // ==========================================================================
    // 3. PRODUCT PROFIT TRACKER (Monthly Resetting + Firebase Sync)
    // ==========================================================================
    const PROFIT_STORAGE_KEY = 'offside_product_profits_v1';
    let allProfitEntries = [];

    function loadProfitsFromLocal() {
      try {
        const raw = localStorage.getItem(PROFIT_STORAGE_KEY);
        return raw ? JSON.parse(raw) : [];
      } catch (e) {
        return [];
      }
    }

    function saveProfitsToLocal(list) {
      try {
        localStorage.setItem(PROFIT_STORAGE_KEY, JSON.stringify(list));
      } catch (e) {}
    }

    function initProfitTrackerDefaults() {
      const monthInput = document.getElementById('profit-month-filter');
      const dateInput = document.getElementById('profit-date');
      if (monthInput && !monthInput.value) {
        monthInput.value = getBDCurrentMonth();
      }
      if (dateInput && !dateInput.value) {
        dateInput.value = getBDTodayISO();
      }
    }

    function updateProfitLivePreview() {
      const qty = Math.max(1, parseFloat(document.getElementById('profit-qty')?.value || 1));
      const buy = parseFloat(document.getElementById('profit-buy-price')?.value || 0);
      const sell = parseFloat(document.getElementById('profit-sell-price')?.value || 0);
      const profit = (sell - buy) * qty;
      const el = document.getElementById('profit-live-preview');
      if (el) {
        el.textContent = `Profit: ${profit >= 0 ? '+' : ''}৳ ${formatBDT(profit)}`;
        el.style.color = profit >= 0 ? 'var(--accent-green)' : 'var(--accent-red, #ef4444)';
      }
    }

    function toggleCustomProfitProduct(val) {
      const customEl = document.getElementById('profit-product-custom');
      if (!customEl) return;
      if (val === '__custom__') {
        customEl.style.display = 'block';
        customEl.required = true;
        customEl.focus();
      } else {
        customEl.style.display = 'none';
        customEl.required = false;
        customEl.value = '';
      }
    }

    async function handleProfitFormSubmit(e) {
      e.preventDefault();
      const selVal = document.getElementById('profit-product-name').value.trim();
      const customVal = (document.getElementById('profit-product-custom')?.value || '').trim();
      const product = selVal === '__custom__' ? customVal : selVal;
      const qty = Math.max(1, parseInt(document.getElementById('profit-qty').value || '1', 10));
      const buyPrice = parseFloat(document.getElementById('profit-buy-price').value || 0);
      const sellPrice = parseFloat(document.getElementById('profit-sell-price').value || 0);
      const date = document.getElementById('profit-date').value || getBDTodayISO();
      if (!product) {
        showToast('Please select or enter a product name.', 'error');
        return;
      }

      const entry = {
        id: Date.now(),
        product,
        qty,
        buy_price: buyPrice,
        sell_price: sellPrice,
        total_cost: buyPrice * qty,
        total_sale: sellPrice * qty,
        profit: (sellPrice - buyPrice) * qty,
        date,
        month: date.slice(0, 7)
      };

      allProfitEntries.unshift(entry);
      saveProfitsToLocal(allProfitEntries);

      await saveProfitItemToFirebase(entry);

      document.getElementById('profit-product-name').value = '';
      toggleCustomProfitProduct('');
      document.getElementById('profit-qty').value = '1';
      document.getElementById('profit-buy-price').value = '';
      document.getElementById('profit-sell-price').value = '';
      updateProfitLivePreview();
      renderProfitTracker();
      showToast(`Saved profit for ${product}: ৳ ${formatBDT(entry.profit)}`, 'success');
    }

    async function deleteProfitEntry(entryId) {
      if (!confirm('Delete this profit entry?')) return;
      allProfitEntries = allProfitEntries.filter(p => p.id !== entryId);
      saveProfitsToLocal(allProfitEntries);
      await removeProfitItemFromFirebase(entryId);
      renderProfitTracker();
      showToast('Profit entry deleted.', 'success');
    }

    function editProfitEntry(entryId) {
      const entry = allProfitEntries.find(p => Number(p.id) === Number(entryId));
      if (!entry) return;
      document.getElementById('edit-profit-id').value = entry.id;
      document.getElementById('edit-profit-product').value = entry.product || '';
      document.getElementById('edit-profit-qty').value = entry.qty || 1;
      document.getElementById('edit-profit-buy').value = entry.buy_price != null ? entry.buy_price : 0;
      document.getElementById('edit-profit-sell').value = entry.sell_price != null ? entry.sell_price : 0;
      document.getElementById('edit-profit-date').value = entry.date || getBDTodayISO();
      updateEditProfitPreview();
      document.getElementById('edit-profit-modal')?.classList.add('active');
    }

    function closeEditProfitModal() {
      document.getElementById('edit-profit-modal')?.classList.remove('active');
    }

    function updateEditProfitPreview() {
      const qty = Math.max(1, parseInt(document.getElementById('edit-profit-qty')?.value || '1', 10));
      const buy = parseFloat(document.getElementById('edit-profit-buy')?.value || 0);
      const sell = parseFloat(document.getElementById('edit-profit-sell')?.value || 0);
      const profit = (sell - buy) * qty;
      const el = document.getElementById('edit-profit-preview');
      if (el) {
        el.textContent = `Updated Net Profit: ${profit >= 0 ? '+' : ''}৳ ${formatBDT(profit)}`;
        el.style.color = profit >= 0 ? 'var(--accent-green)' : 'var(--accent-red, #ef4444)';
        el.style.background = profit >= 0 ? 'rgba(16,185,129,0.1)' : 'rgba(239,68,68,0.1)';
      }
    }

    async function saveEditedProfitEntry(e) {
      e.preventDefault();
      const entryId = Number(document.getElementById('edit-profit-id').value);
      const idx = allProfitEntries.findIndex(p => Number(p.id) === entryId);
      if (idx === -1) return;

      const product = document.getElementById('edit-profit-product').value.trim();
      const qty = Math.max(1, parseInt(document.getElementById('edit-profit-qty').value || '1', 10));
      const buyPrice = parseFloat(document.getElementById('edit-profit-buy').value || 0);
      const sellPrice = parseFloat(document.getElementById('edit-profit-sell').value || 0);
      const date = document.getElementById('edit-profit-date').value || getBDTodayISO();
      if (!product) return;

      const prevProfit = parseFloat(allProfitEntries[idx].profit || 0);
      const updated = {
        ...allProfitEntries[idx],
        id: entryId,
        product,
        qty,
        buy_price: buyPrice,
        sell_price: sellPrice,
        total_cost: buyPrice * qty,
        total_sale: sellPrice * qty,
        profit: (sellPrice - buyPrice) * qty,
        date,
        month: date.slice(0, 7)
      };

      allProfitEntries[idx] = updated;
      saveProfitsToLocal(allProfitEntries);
      await saveProfitItemToFirebase(updated);

      closeEditProfitModal();
      renderProfitTracker();
      updateBusinessSummary();
      if (typeof logActivity === 'function') {
        logActivity('Edited Profit', product, `Profit: ৳ ${formatBDT(prevProfit)} → ৳ ${formatBDT(updated.profit)}`);
      }
      showToast(`Updated ${product} (Profit: ৳ ${formatBDT(updated.profit)})`, 'success');
    }

    function updateProfitNavBadge() {
      const curMonth = getBDCurrentMonth();
      const monthNet = allProfitEntries
        .filter(p => (p.month || (p.date || '').slice(0, 7)) === curMonth)
        .reduce((sum, p) => sum + parseFloat(p.profit || 0), 0);
      const badge = document.getElementById('nav-badge-profit-month');
      if (badge) {
        const monthShort = new Intl.DateTimeFormat('en-US', { month: 'short', timeZone: 'Asia/Dhaka' }).format(new Date());
        badge.textContent = `${monthShort}: ৳ ${formatBDT(monthNet)}`;
      }
    }

    function renderProfitTracker() {
      initProfitTrackerDefaults();
      const selectedMonth = document.getElementById('profit-month-filter')?.value || getBDCurrentMonth();
      const filtered = allProfitEntries.filter(p => (p.month || (p.date || '').slice(0, 7)) === selectedMonth);

      let totalSales = 0, totalCost = 0, totalProfit = 0;
      filtered.forEach(p => {
        totalSales += parseFloat(p.total_sale || 0);
        totalCost += parseFloat(p.total_cost || 0);
        totalProfit += parseFloat(p.profit || 0);
      });

      const margin = totalCost > 0 ? ((totalProfit / totalCost) * 100).toFixed(1) : '0.0';
      const [yr, mo] = selectedMonth.split('-');
      const monthLabel = yr && mo ? new Date(Number(yr), Number(mo) - 1, 1).toLocaleString('en-US', { month: 'long', year: 'numeric' }) : selectedMonth;

      const setTxt = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
      setTxt('profit-kpi-sales', formatBDT(totalSales));
      setTxt('profit-kpi-cost', formatBDT(totalCost));
      setTxt('profit-kpi-net', formatBDT(totalProfit));
      setTxt('profit-kpi-count', String(filtered.length));
      setTxt('profit-month-label', monthLabel);
      setTxt('profit-kpi-margin', `${margin}% avg margin`);
      setTxt('profit-table-count-pill', `${filtered.length} ${filtered.length === 1 ? 'item' : 'items'}`);

      const grid = document.getElementById('profit-cards-grid');
      const emptyEl = document.getElementById('profit-empty-state');
      if (!grid) return;
      grid.innerHTML = '';

      if (filtered.length === 0) {
        if (emptyEl) emptyEl.style.display = 'block';
      } else {
        if (emptyEl) emptyEl.style.display = 'none';
        filtered.forEach((p) => {
          const prof = parseFloat(p.profit || 0);
          const mPct = p.total_cost > 0 ? ((prof / p.total_cost) * 100).toFixed(1) : '0.0';
          const isPos = prof >= 0;
          const accent = isPos ? 'var(--accent-green)' : 'var(--accent-red, #ef4444)';
          const accentBg = isPos ? 'rgba(16,185,129,0.12)' : 'rgba(239,68,68,0.12)';
          const card = document.createElement('div');
          card.style.cssText = `background:var(--bg-card);border:1px solid var(--border-subtle);border-top:3px solid ${accent};border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:12px;transition:transform 0.22s ease,box-shadow 0.22s ease;box-shadow:0 6px 18px -8px rgba(0,0,0,0.25);`;
          card.onmouseenter = () => { card.style.transform = 'translateY(-3px)'; };
          card.onmouseleave = () => { card.style.transform = 'translateY(0)'; };
          card.innerHTML = `
            <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;">
              <div style="display:flex;align-items:center;gap:10px;min-width:0;">
                <span style="width:38px;height:38px;border-radius:11px;background:${accentBg};color:${accent};display:inline-flex;align-items:center;justify-content:center;font-size:1rem;flex-shrink:0;">
                  <i class="fa-solid fa-bag-shopping"></i>
                </span>
                <div style="min-width:0;">
                  <div style="font-family:'Outfit',sans-serif;font-weight:700;font-size:1.05rem;color:var(--text-main);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${escapeHtml(p.product)}</div>
                  <div style="font-size:0.75rem;color:var(--text-muted);margin-top:2px;">
                    <i class="fa-regular fa-calendar" style="margin-right:4px;"></i>${formatDateDisplay(p.date)} • <strong>${p.qty || 1} pcs</strong>
                  </div>
                </div>
              </div>
              <div style="display:flex;align-items:center;gap:4px;flex-shrink:0;">
                <button class="action-btn" onclick="editProfitEntry(${p.id})" title="Edit Entry">
                  <i class="fa-solid fa-pen-to-square"></i>
                </button>
                <button class="action-btn del" onclick="deleteProfitEntry(${p.id})" title="Delete Entry">
                  <i class="fa-solid fa-trash"></i>
                </button>
              </div>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
              <div style="background:var(--bg-input);border:1px solid var(--border-subtle);border-radius:10px;padding:9px 11px;">
                <div style="font-size:0.7rem;text-transform:uppercase;letter-spacing:0.5px;color:var(--text-muted);">Buying Price</div>
                <div style="font-family:'Outfit',sans-serif;font-weight:700;font-size:0.95rem;color:var(--text-main);margin-top:2px;">৳ ${formatBDT(p.total_cost)}</div>
              </div>
              <div style="background:var(--bg-input);border:1px solid var(--border-subtle);border-radius:10px;padding:9px 11px;">
                <div style="font-size:0.7rem;text-transform:uppercase;letter-spacing:0.5px;color:var(--text-muted);">Selling Price</div>
                <div style="font-family:'Outfit',sans-serif;font-weight:700;font-size:0.95rem;color:var(--text-main);margin-top:2px;">৳ ${formatBDT(p.total_sale)}</div>
              </div>
            </div>
            <div style="display:flex;align-items:center;justify-content:space-between;padding:10px 12px;border-radius:11px;background:${accentBg};">
              <div>
                <div style="font-size:0.7rem;font-weight:600;color:${accent};text-transform:uppercase;letter-spacing:0.5px;">Net Profit</div>
                <div style="font-family:'Outfit',sans-serif;font-weight:800;font-size:1.18rem;color:${accent};">${isPos ? '+' : ''}৳ ${formatBDT(prof)}</div>
              </div>
              <span style="padding:5px 10px;border-radius:999px;font-size:0.76rem;font-weight:700;background:var(--bg-card);color:${accent};border:1px solid ${accent};">${mPct}% Margin</span>
            </div>
          `;
          grid.appendChild(card);
        });
      }
      updateProfitNavBadge();
      renderMonthlyProfitChart();
    }

    function renderMonthlyProfitChart() {
      const container = document.getElementById('monthly-profit-chart');
      if (!container) return;

      // Build last 6 months in YYYY-MM based on BD date
      const todayParts = getBDTodayISO().split('-');
      const baseYear = parseInt(todayParts[0], 10);
      const baseMonth = parseInt(todayParts[1], 10) - 1;
      const months = [];
      for (let i = 5; i >= 0; i--) {
        const d = new Date(baseYear, baseMonth - i, 1);
        const ym = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`;
        const label = d.toLocaleString('en-US', { month: 'short' });
        months.push({ ym, label, sales: 0, expense: 0, profit: 0 });
      }

      const monthMap = Object.fromEntries(months.map(m => [m.ym, m]));
      if (Array.isArray(allRecords)) {
        allRecords.forEach(r => {
          const ym = String(r.date || '').slice(0, 7);
          if (monthMap[ym]) monthMap[ym].sales += parseFloat(r.total_bill || 0);
        });
      }
      if (Array.isArray(allExpenseRecords)) {
        allExpenseRecords.forEach(e => {
          const ym = String(e.date || '').slice(0, 7);
          if (monthMap[ym]) monthMap[ym].expense += parseFloat(e.amount || 0);
        });
      }
      if (Array.isArray(allProfitEntries)) {
        allProfitEntries.forEach(p => {
          const ym = p.month || String(p.date || '').slice(0, 7);
          if (monthMap[ym]) monthMap[ym].profit += Math.max(0, parseFloat(p.profit || 0));
        });
      }

      const maxVal = Math.max(
        1,
        ...months.flatMap(m => [m.sales, m.expense, m.profit])
      );

      container.innerHTML = months.map(m => {
        const hSales = Math.max(4, Math.round((m.sales / maxVal) * 118));
        const hExp = Math.max(4, Math.round((m.expense / maxVal) * 118));
        const hProf = Math.max(4, Math.round((m.profit / maxVal) * 118));
        return `
          <div style="display:flex;flex-direction:column;align-items:center;gap:6px;height:100%;justify-content:flex-end;">
            <div style="display:flex;align-items:flex-end;gap:4px;height:124px;width:100%;justify-content:center;">
              <div title="Sales: ৳ ${formatBDT(m.sales)}" style="width:12px;height:${hSales}px;border-radius:4px 4px 0 0;background:linear-gradient(180deg,#60a5fa,#2563eb);transition:height 0.4s ease;"></div>
              <div title="Expense: ৳ ${formatBDT(m.expense)}" style="width:12px;height:${hExp}px;border-radius:4px 4px 0 0;background:linear-gradient(180deg,#f87171,#dc2626);transition:height 0.4s ease;"></div>
              <div title="Profit: ৳ ${formatBDT(m.profit)}" style="width:12px;height:${hProf}px;border-radius:4px 4px 0 0;background:linear-gradient(180deg,#34d399,#059669);transition:height 0.4s ease;"></div>
            </div>
            <div style="font-size:0.74rem;font-weight:700;color:var(--text-main);">${m.label}</div>
            <div style="font-size:0.65rem;color:var(--accent-green);font-weight:600;">৳${formatBDT(m.profit)}</div>
          </div>
        `;
      }).join('');
    }

    // Initialize local + Firebase listener for Product Profits (attached after auth)
    allProfitEntries = loadProfitsFromLocal();
    updateProfitNavBadge();
    let profitSyncBound = false;
    let profitFbPath = 'product_profits';
    const PROFIT_FALLBACK_PATHS = ['product_profits', 'settings/product_profits', 'settings/steadfast/product_profits'];

    async function saveProfitItemToFirebase(entry) {
      if (typeof rtdb === 'undefined' || !rtdb) return false;
      const startIdx = Math.max(0, PROFIT_FALLBACK_PATHS.indexOf(profitFbPath));
      for (let i = startIdx; i < PROFIT_FALLBACK_PATHS.length; i++) {
        const tryPath = PROFIT_FALLBACK_PATHS[i];
        try {
          await rtdb.ref(tryPath + '/' + entry.id).set(entry);
          if (tryPath !== profitFbPath) {
            rtdb.ref(profitFbPath).off();
            profitFbPath = tryPath;
            bindProfitListenerAt(profitFbPath);
          }
          return true;
        } catch (err) {
          console.warn(`Firebase profit write failed at ${tryPath}:`, err && err.message ? err.message : err);
        }
      }
      showToast('⚠️ Cloud sync failed! Please refresh and check login.', 'error');
      return false;
    }

    async function removeProfitItemFromFirebase(entryId) {
      if (typeof rtdb === 'undefined' || !rtdb) return;
      try {
        await rtdb.ref(profitFbPath + '/' + entryId).remove();
      } catch (err) {
        console.warn('Firebase profit delete failed:', err);
      }
    }

    function bindProfitListenerAt(path) {
      rtdb.ref(path).off();
      rtdb.ref(path).on('value', (snapshot) => {
        const val = snapshot.val();
        if (val) {
          const cloudEntries = Object.values(val);
          const cloudIds = new Set(cloudEntries.map(x => Number(x.id)));
          const localOnly = allProfitEntries.filter(x => x && x.id && !cloudIds.has(Number(x.id)));
          if (localOnly.length > 0) {
            localOnly.forEach(item => saveProfitItemToFirebase(item));
          }
          allProfitEntries = [...cloudEntries, ...localOnly].sort((a, b) => (b.id || 0) - (a.id || 0));
          saveProfitsToLocal(allProfitEntries);
        } else if (allProfitEntries.length > 0) {
          allProfitEntries.forEach(item => {
            if (item && item.id) saveProfitItemToFirebase(item);
          });
        }
        updateProfitNavBadge();
        renderProfitTracker();
        updateBusinessSummary();
      }, (err) => {
        const nextIdx = PROFIT_FALLBACK_PATHS.indexOf(path) + 1;
        if (nextIdx > 0 && nextIdx < PROFIT_FALLBACK_PATHS.length) {
          profitFbPath = PROFIT_FALLBACK_PATHS[nextIdx];
          bindProfitListenerAt(profitFbPath);
        }
      });
    }

    function initProfitAndActivityRealtime() {
      if (typeof rtdb === 'undefined' || !rtdb || profitSyncBound) return;
      profitSyncBound = true;
      bindProfitListenerAt(profitFbPath);
      rtdb.ref('activity_logs').limitToLast(100).on('value', (snap) => {
        const val = snap.val();
        if (val) {
          allActivityLogs = Object.values(val).sort((a, b) => (b.id || 0) - (a.id || 0));
          try {
            localStorage.setItem(ACTIVITY_LOG_KEY, JSON.stringify(allActivityLogs));
          } catch (e) {}
        }
      }, () => {});
    }

    // ==========================================================================
    // 4. DAILY / MONTHLY FULL BUSINESS SUMMARY
    // ==========================================================================
    let businessSummaryMode = 'today';

    function setBusinessSummaryMode(mode) {
      businessSummaryMode = mode === 'month' ? 'month' : 'today';
      const btnToday = document.getElementById('bs-btn-today');
      const btnMonth = document.getElementById('bs-btn-month');
      if (btnToday && btnMonth) {
        const isToday = businessSummaryMode === 'today';
        btnToday.style.background = isToday ? 'var(--accent-green)' : 'transparent';
        btnToday.style.color = isToday ? '#0f172a' : 'var(--text-muted)';
        btnMonth.style.background = !isToday ? 'var(--accent-green)' : 'transparent';
        btnMonth.style.color = !isToday ? '#0f172a' : 'var(--text-muted)';
      }
      updateBusinessSummary();
    }

    function updateBusinessSummary() {
      const todayISO = getBDTodayISO();
      const monthISO = getBDCurrentMonth();
      const isToday = businessSummaryMode === 'today';
      const matchPeriod = (d) => {
        if (!d) return false;
        const s = String(d).trim();
        return isToday ? s === todayISO : s.slice(0, 7) === monthISO;
      };

      let sales = 0, collected = 0, expenses = 0, profit = 0;
      if (Array.isArray(allRecords)) {
        allRecords.forEach(r => {
          if (matchPeriod(r.date)) {
            sales += parseFloat(r.total_bill || 0);
            collected += parseFloat(r.amount_received || 0);
          }
        });
      }
      if (Array.isArray(allExpenseRecords)) {
        allExpenseRecords.forEach(e => {
          if (matchPeriod(e.date)) {
            expenses += parseFloat(e.amount || 0);
          }
        });
      }
      if (Array.isArray(allProfitEntries)) {
        allProfitEntries.forEach(p => {
          if (matchPeriod(p.date)) {
            profit += parseFloat(p.profit || 0);
          }
        });
      }

      const setTxt = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
      setTxt('bs-period-label', isToday ? `• Today (${todayISO})` : `• This Month (${monthISO})`);
      setTxt('bs-val-sales', `৳ ${formatBDT(sales)}`);
      setTxt('bs-val-collected', `৳ ${formatBDT(collected)}`);
      setTxt('bs-val-expense', `৳ ${formatBDT(expenses)}`);
      setTxt('bs-val-profit', `${profit >= 0 ? '' : '-'}৳ ${formatBDT(Math.abs(profit))}`);
    }

    updateBusinessSummary();
    setInterval(updateBusinessSummary, 5000);

    // ==========================================================================
    // 5. INVOICE -> CUSTOMER LEDGER & PRODUCT PROFIT AUTO-SYNC
    // ==========================================================================
    async function syncInvoiceToLedgerAndProfit(invoiceObj) {
      if (!invoiceObj || !invoiceObj.invoiceNumber) return;

      // 1) Sync to Customer Ledger
      const totalBill = parseFloat(invoiceObj.totalAmount || 0);
      const paidAmt = parseFloat(invoiceObj.paidAmount || 0);
      const dueAmt = totalBill - paidAmt;
      const existingLedger = Array.isArray(allRecords)
        ? allRecords.find(r => (r.invoice_no || '').trim() === invoiceObj.invoiceNumber.trim())
        : null;

      const ledgerPayload = {
        ...(existingLedger || {}),
        date: invoiceObj.date || getBDTodayISO(),
        client_name: invoiceObj.customerName || 'Customer',
        phone: invoiceObj.customerPhone || '',
        invoice_no: invoiceObj.invoiceNumber,
        total_bill: totalBill,
        bill_history: existingLedger && Array.isArray(existingLedger.bill_history) && existingLedger.bill_history.length > 1
          ? existingLedger.bill_history
          : [totalBill],
        amount_received: paidAmt,
        receivable_due: dueAmt,
        payment_method: invoiceObj.paymentMethod || 'Cash on Delivery (COD)',
        notes: (existingLedger && existingLedger.notes) || 'Auto-synced from Invoice Studio',
        status: computeStatus(totalBill, paidAmt)
      };

      if (typeof saveRecord === 'function') {
        try {
          await saveRecord(ledgerPayload);
        } catch (err) {
          console.warn('Invoice -> Ledger sync failed:', err);
        }
      }

      // 2) Sync items to Product Profit Tracker
      if (Array.isArray(invoiceObj.items) && invoiceObj.items.length > 0) {
        const invDate = invoiceObj.date || getBDTodayISO();
        const invMonth = invDate.slice(0, 7);
        for (let i = 0; i < invoiceObj.items.length; i++) {
          const item = invoiceObj.items[i];
          if (!item || !item.name) continue;
          const entryId = Number(invoiceObj.id) * 100 + i;
          const existingProfit = allProfitEntries.find(p => Number(p.id) === entryId);
          const qty = Math.max(1, parseInt(item.qty || 1, 10));
          const sellPrice = parseFloat(item.unitPrice || 0);
          const buyPrice = existingProfit ? parseFloat(existingProfit.buy_price || 0) : 0;
          const totalSale = parseFloat(item.total != null ? item.total : (sellPrice * qty));
          const totalCost = buyPrice * qty;

          const profitEntry = {
            id: entryId,
            product: `${item.name}${item.size ? ' (' + item.size + ')' : ''}`,
            qty,
            buy_price: buyPrice,
            sell_price: sellPrice,
            total_cost: totalCost,
            total_sale: totalSale,
            profit: totalSale - totalCost,
            date: invDate,
            month: invMonth
          };

          const pIdx = allProfitEntries.findIndex(p => Number(p.id) === entryId);
          if (pIdx !== -1) {
            allProfitEntries[pIdx] = profitEntry;
          } else {
            allProfitEntries.unshift(profitEntry);
          }

          await saveProfitItemToFirebase(profitEntry);
        }
        saveProfitsToLocal(allProfitEntries);
        updateProfitNavBadge();
        if (currentMainTab === 'profit') renderProfitTracker();
      }

      updateBusinessSummary();
    }

    // ==========================================================================
    // 6. EDIT HISTORY / ACTIVITY LOG (Firebase + LocalStorage)
    // ==========================================================================
    const ACTIVITY_LOG_KEY = 'offside_activity_logs_v1';
    let allActivityLogs = [];

    try {
      const rawLogs = localStorage.getItem(ACTIVITY_LOG_KEY);
      allActivityLogs = rawLogs ? JSON.parse(rawLogs) : [];
    } catch (e) {
      allActivityLogs = [];
    }

    function logActivity(action, target, details) {
      const userObj = (typeof fbAuth !== 'undefined' && fbAuth && fbAuth.currentUser) ? fbAuth.currentUser : null;
      const userName = userObj ? (userObj.displayName || userObj.email || 'Member') : 'Member';
      const nowStr = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Dhaka',
        day: '2-digit',
        month: 'short',
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      }).format(new Date());

      const entry = {
        id: Date.now(),
        time: nowStr + ' BST',
        user: userName,
        action,
        target: target || '-',
        details: details || ''
      };

      allActivityLogs.unshift(entry);
      if (allActivityLogs.length > 100) allActivityLogs = allActivityLogs.slice(0, 100);
      try {
        localStorage.setItem(ACTIVITY_LOG_KEY, JSON.stringify(allActivityLogs));
      } catch (e) {}

      if (typeof rtdb !== 'undefined' && rtdb) {
        rtdb.ref('activity_logs/' + entry.id).set(entry).catch(() => {});
      }
    }

    function openActivityLogModal() {
      const listEl = document.getElementById('activity-log-list');
      const emptyEl = document.getElementById('activity-log-empty');
      if (listEl) {
        listEl.innerHTML = '';
        if (!allActivityLogs.length) {
          if (emptyEl) emptyEl.style.display = 'block';
        } else {
          if (emptyEl) emptyEl.style.display = 'none';
          allActivityLogs.slice(0, 50).forEach(log => {
            const div = document.createElement('div');
            div.style.cssText = 'padding:10px 12px;border-radius:10px;background:var(--bg-input);border:1px solid var(--border-subtle);display:flex;justify-content:space-between;align-items:flex-start;gap:10px;';
            div.innerHTML = `
              <div style="min-width:0;">
                <div style="font-size:0.82rem;font-weight:700;color:var(--text-main);">
                  <span style="color:var(--accent-green);margin-right:6px;">[${escapeHtml(log.action)}]</span>
                  ${escapeHtml(log.target)}
                </div>
                <div style="font-size:0.78rem;color:var(--text-muted);margin-top:2px;">${escapeHtml(log.details)}</div>
                <div style="font-size:0.7rem;color:var(--text-dim);margin-top:4px;"><i class="fa-regular fa-user" style="margin-right:4px;"></i>${escapeHtml(log.user)}</div>
              </div>
              <span style="font-size:0.7rem;color:var(--text-muted);white-space:nowrap;">${escapeHtml(log.time)}</span>
            `;
            listEl.appendChild(div);
          });
        }
      }
      document.getElementById('activity-log-modal')?.classList.add('active');
    }

    function closeActivityLogModal() {
      document.getElementById('activity-log-modal')?.classList.remove('active');
    }
  </script>
</body>
</html>
'''

# Replace placeholders
final_html = (
    HTML_CONTENT
    .replace('__LOGO_DATA__', logo_base64)
    .replace('__STEADFAST_RELAY_GS__', steadfast_relay_gs)
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Successfully generated index.html. Total size: {os.path.getsize('index.html')} bytes.")
