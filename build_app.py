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

HTML_CONTENT = r'''<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OFFSIDE EXPORTS | কাস্টমার পেমেন্ট ও বাকি হিসাব (Customer Ledger & Accounts)</title>
  <link rel="icon" type="image/jpeg" href="__LOGO_DATA__">

  <!-- Google Fonts: Outfit & Plus Jakarta Sans & Hind Siliguri for Bengali -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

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
      font-family: 'Plus Jakarta Sans', 'Hind Siliguri', -apple-system, BlinkMacSystemFont, sans-serif;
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

    /* Cashbook Specific KPI Cards */
    .kpi-card.cash-fund::before { background: linear-gradient(90deg, #10b981, #34d399); }
    .kpi-card.bkash-fund::before { background: linear-gradient(90deg, #e2136e, #ff529c); }
    .kpi-card.rocket-fund::before { background: linear-gradient(90deg, #8b1fa8, #d16ce9); }
    .kpi-card.total-vault::before { background: linear-gradient(90deg, #d4af37, #3b82f6); }

    .kpi-card.cash-fund .kpi-icon-wrap { background: rgba(16, 185, 129, 0.15); color: var(--accent-green); }
    .kpi-card.bkash-fund .kpi-icon-wrap { background: rgba(226, 19, 110, 0.15); color: var(--accent-bkash); }
    .kpi-card.rocket-fund .kpi-icon-wrap { background: rgba(139, 31, 168, 0.15); color: var(--accent-rocket); }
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
      font-family: 'Plus Jakarta Sans', 'Hind Siliguri', sans-serif;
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
            <span>কাস্টমার পেমেন্ট ও বাকি খাতা</span>
          </div>
        </div>
      </a>

      <!-- User's Requested Payment Numbers Bar (Click to Copy) -->
      <div class="payment-pills-bar">
        <div class="pay-pill bkash" onclick="copyPaymentNumber('01834093932', 'bKash')" title="ক্লিক করে bKash নাম্বার কপি করুন">
          <i class="fa-solid fa-mobile-screen"></i>
          <span>bKash: <strong>01834093932</strong></span>
          <span class="copy-chip"><i class="fa-regular fa-copy"></i> কপি</span>
        </div>

        <div class="pay-pill rocket" onclick="copyPaymentNumber('018927170930', 'Rocket')" title="ক্লিক করে Rocket নাম্বার কপি করুন">
          <i class="fa-solid fa-bolt"></i>
          <span>Rocket: <strong>018927170930</strong></span>
          <span class="copy-chip"><i class="fa-regular fa-copy"></i> কপি</span>
        </div>

        <a href="https://wa.me/8801892717093" target="_blank" class="pay-pill whatsapp" title="WhatsApp এ মেসেজ পাঠান">
          <i class="fa-brands fa-whatsapp"></i>
          <span>WhatsApp: <strong>01892717093</strong></span>
        </a>

        <button type="button" class="pay-pill invoice-nav-pill" id="header-btn-invoice" onclick="switchMainTab('invoice')" title="কাস্টমারের জন্য অফসাইড এক্সপোর্টস ইনভয়েস তৈরি ও ডাউনলোড করুন">
          <i class="fa-solid fa-file-invoice-dollar"></i>
          <span>ইনভয়েস জেনারেটর</span>
          <span class="copy-chip" id="nav-badge-invoice-count">0</span>
        </button>
      </div>

      <!-- Database Status, Theme Switcher & New Customer Button -->
      <div class="header-actions">
        <div class="db-status-pill" id="db-status-indicator" title="ডাটাবেজ কানেকশন স্ট্যাটাস">
          <span class="status-dot-pulse"></span>
          <span id="db-status-text">SQLite Database Connected</span>
        </div>

        <button type="button" class="theme-toggle-btn" id="theme-toggle-btn" onclick="toggleTheme()" title="লাইট / ডার্ক মোড পরিবর্তন করুন" aria-label="Toggle Light or Dark theme">
          <i class="fa-solid fa-sun" id="theme-toggle-icon"></i>
        </button>

        <button class="btn btn-primary" onclick="openAddModal()">
          <i class="fa-solid fa-user-plus"></i>
          <span>হিসাব যোগ করুন</span>
        </button>
      </div>

    </div>
  </header>

  <main class="container">

    <!-- ==========================================================================
         MASTER TABS: 1. কাস্টমার বাকি খাতা  |  2. ক্যাশ ও বিকাশ ক্যাশ খাতা
         ========================================================================== -->
    <section class="master-nav-section">
      <div class="master-nav-tabs">
        <button class="master-tab-btn active" id="tab-btn-customer" onclick="switchMainTab('customer')">
          <i class="fa-solid fa-users-rectangle"></i>
          <span>কাস্টমার বাকি খাতা (Customer Ledger)</span>
          <span class="master-tab-badge" id="nav-badge-customer-count">0 জন</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-cashbook" onclick="switchMainTab('cashbook')">
          <i class="fa-solid fa-wallet"></i>
          <span>ক্যাশ ও বিকাশ খাতা (Cash & bKash Register)</span>
          <span class="master-tab-badge green" id="nav-badge-cash-net">ক্যাশ: ৳ 0</span>
          <span class="master-tab-badge pink" id="nav-badge-bkash-net">বিকাশ: ৳ 0</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-expense" onclick="switchMainTab('expense')">
          <i class="fa-solid fa-receipt"></i>
          <span>দৈনিক খরচ খাতা (Expense Tracker)</span>
          <span class="master-tab-badge red" id="nav-badge-expense-total">খরচ: ৳ 0</span>
        </button>
        <button class="master-tab-btn" id="tab-btn-partner" onclick="switchMainTab('partner')">
          <i class="fa-solid fa-handshake"></i>
          <span>৪ পার্টনারের শুক্রবারের তহবিল (Partners Fund)</span>
          <span class="master-tab-badge purple" id="nav-badge-partner-balance">ফান্ড: ৳ 0</span>
        </button>
      </div>
    </section>

    <!-- ==========================================================================
         VIEW 1: CUSTOMER LEDGER (কাস্টমার বাকি খাতা)
         ========================================================================== -->
    <div id="view-customer-ledger">
    <!-- ==========================================================================
         2. KPI SUMMARY METRIC CARDS (Matching Google Sheet Top Row)
         ========================================================================== -->
    <section class="summary-section">
      <div class="kpi-grid">

        <!-- Total Bill -->
        <div class="kpi-card bill">
          <div class="kpi-header">
            <span class="kpi-title">মোট বিক্রি (Total Bill)</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-file-invoice-dollar"></i></div>
          </div>
          <div class="kpi-value">৳ <span id="kpi-total-bill">0</span></div>
          <div class="kpi-meta">
            <i class="fa-solid fa-arrow-trend-up"></i>
            <span>সকল অর্ডারের সমন্বিত মূল্য</span>
          </div>
        </div>

        <!-- Total Received -->
        <div class="kpi-card received">
          <div class="kpi-header">
            <span class="kpi-title">মোট আদায় (Received)</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-trend-up"></i></div>
          </div>
          <div class="kpi-value">৳ <span id="kpi-total-received">0</span></div>
          <div class="kpi-meta">
            <span>আদায় হার: <strong id="kpi-collection-rate">0%</strong></span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill" id="kpi-progress-bar" style="width: 0%;"></div>
          </div>
        </div>

        <!-- Total Receivable / Due -->
        <div class="kpi-card due">
          <div class="kpi-header">
            <span class="kpi-title">মোট বাকি (Receivable / Due)</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-hand-holding-dollar"></i></div>
          </div>
          <div class="kpi-value">৳ <span id="kpi-total-due">0</span></div>
          <div class="kpi-meta">
            <i class="fa-solid fa-triangle-exclamation" style="color: var(--accent-red);"></i>
            <span>গ্রাহকদের কাছে পাওনা বাকি টাকা</span>
          </div>
        </div>

        <!-- Customer Summary Breakdown -->
        <div class="kpi-card clients">
          <div class="kpi-header">
            <span class="kpi-title">কাস্টমার সামারি</span>
            <div class="kpi-icon-wrap"><i class="fa-solid fa-users"></i></div>
          </div>
          <div class="kpi-value"><span id="kpi-total-clients">0</span> <span style="font-size: 1rem; font-weight: normal; color: var(--text-muted);">জন</span></div>
          <div class="kpi-meta" style="flex-wrap: wrap; gap: 8px;">
            <span style="color: var(--accent-green);"><i class="fa-solid fa-circle-check"></i> পরিশোধ: <strong id="kpi-paid-count">0</strong></span>
            <span style="color: var(--accent-amber);"><i class="fa-solid fa-circle-half-stroke"></i> আংশিক: <strong id="kpi-partial-count">0</strong></span>
            <span style="color: var(--accent-red);"><i class="fa-solid fa-circle-xmark"></i> বাকি: <strong id="kpi-due-count">0</strong></span>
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
            <input type="text" id="table-search-input" class="search-input" placeholder="কাস্টমারের নাম, ইনভয়েস নং বা ফোন দিয়ে খুঁজুন..." oninput="filterRecords()">
          </div>

          <div class="toolbar-actions">
            <button class="btn btn-outline btn-sm" onclick="exportToExcelCSV()" title="এক্সেল ফাইল ডাউনলোড করুন">
              <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
              <span>Excel (CSV)</span>
            </button>

            <button class="btn btn-outline btn-sm" onclick="printTableReport()" title="লেজার প্রিন্ট বা পিডিএফ করুন">
              <i class="fa-solid fa-print"></i>
              <span>প্রিন্ট / PDF</span>
            </button>

            <button class="btn btn-outline btn-sm" onclick="openBackupModal()" title="ডাটাবেজ ব্যাকআপ ও রিস্টোর">
              <i class="fa-solid fa-database" style="color: #38bdf8;"></i>
              <span>ডাটাবেজ ব্যাকআপ</span>
            </button>

            <button class="btn btn-success btn-sm" onclick="openAddModal()">
              <i class="fa-solid fa-plus"></i>
              <span>নতুন কাস্টমার</span>
            </button>
          </div>
        </div>

        <!-- Bottom Row: Filter Pills (All, Due, Partial, Paid, Payment Methods) -->
        <div class="filter-tabs-row">
          <div class="status-filter-pills">
            <button class="filter-pill active" onclick="setStatusFilter('all', this)">
              <i class="fa-solid fa-list-ul"></i> সব কাস্টমার <span class="count-tag" id="filter-count-all">0</span>
            </button>
            <button class="filter-pill due-pill" onclick="setStatusFilter('due', this)">
              <i class="fa-solid fa-circle-xmark" style="color: var(--accent-red);"></i> বাকি আছে <span class="count-tag" id="filter-count-due">0</span>
            </button>
            <button class="filter-pill partial-pill" onclick="setStatusFilter('partial', this)">
              <i class="fa-solid fa-circle-half-stroke" style="color: var(--accent-amber);"></i> আংশিক পরিশোধ <span class="count-tag" id="filter-count-partial">0</span>
            </button>
            <button class="filter-pill paid-pill" onclick="setStatusFilter('paid', this)">
              <i class="fa-solid fa-circle-check" style="color: var(--accent-green);"></i> সম্পূর্ণ পরিশোধ <span class="count-tag" id="filter-count-paid">0</span>
            </button>
          </div>

          <div class="filter-dropdowns">
            <select id="method-filter-select" class="select-input" onchange="filterRecords()">
              <option value="all">💳 সকল পেমেন্ট মাধ্যম</option>
              <option value="bKash">bKash</option>
              <option value="Rocket">Rocket</option>
              <option value="Cash">Cash (নগদ)</option>
              <option value="Nagad">Nagad</option>
              <option value="none">পেমেন্ট মেথড ছাড়া</option>
            </select>

            <select id="sort-select" class="select-input" onchange="filterRecords()">
              <option value="date-desc">তারিখ: নতুন আগে</option>
              <option value="date-asc">তারিখ: পুরাতন আগে</option>
              <option value="due-desc">বাকি টাকা: বেশি আগে</option>
              <option value="bill-desc">মোট বিল: বেশি আগে</option>
              <option value="name-asc">নাম: A - Z</option>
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
            <span>কাস্টমার রসিদ ও বাকি খাতা (Client Receipts & Receivables)</span>
          </div>
          <div class="table-sub-hint">
            <i class="fa-solid fa-shield-halved" style="color: #10b981;"></i>
            <span>অটো-সেভ সক্রিয়: ওয়েবসাইট বন্ধ করলেও ডাটা সংরক্ষিত থাকবে</span>
          </div>
        </div>

        <div class="table-responsive">
          <table class="ledger-table" id="main-ledger-table">
            <thead>
              <tr>
                <th style="width: 40px;" class="text-center">#</th>
                <th style="min-width: 105px;">তারিখ (Date)</th>
                <th style="min-width: 160px;">কাস্টমারের নাম (Client Name)</th>
                <th style="min-width: 100px;">অর্ডার / ইনভয়েস নং</th>
                <th class="text-right" style="min-width: 110px;">মোট বিল (BDT)</th>
                <th class="text-right" style="min-width: 110px;">জমা দিয়েছে (Received)</th>
                <th class="text-right" style="min-width: 120px;">বাকি আছে (Due)</th>
                <th style="min-width: 110px;">পেমেন্ট মেথড</th>
                <th style="min-width: 110px;">পরিশোধের তারিখ</th>
                <th class="text-center" style="min-width: 90px;">স্ট্যাটাস</th>
                <th style="min-width: 140px;">নোটস</th>
                <th class="text-right" style="min-width: 140px;">অ্যাকশন</th>
              </tr>
            </thead>
            <tbody id="ledger-table-body">
              <!-- Rendered via JavaScript -->
            </tbody>
          </table>
        </div>

        <div id="table-empty-placeholder" class="empty-state" style="display: none;">
          <i class="fa-solid fa-folder-open"></i>
          <h3>কোনো রেকর্ড পাওয়া যায় নি</h3>
          <p>আপনার সার্চ বা ফিল্টারের সাথে মিলে এমন কোনো কাস্টমার তথ্য নেই।</p>
        </div>

      </div>
    </section>
    </div><!-- End of view-customer-ledger -->

    <!-- ==========================================================================
         VIEW 2: CASH & BKASH REGISTER (ক্যাশ ও বিকাশ ক্যাশ খাতা)
         ========================================================================== -->
    <div id="view-cash-register" style="display: none;">

      <!-- 1. Cash & bKash KPI Summary Cards -->
      <section class="summary-section">
        <div class="kpi-grid">

          <!-- Cash in Hand KPI -->
          <div class="kpi-card cash-fund">
            <div class="kpi-header">
              <span class="kpi-title">নগদ ক্যাশ ফান্ড (Cash in Hand)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-wave"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="cash-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-green);"><i class="fa-solid fa-arrow-down"></i> মোট নগদ জমা: ৳<strong id="cash-in-total">0</strong></span>
            </div>
          </div>

          <!-- bKash Balance KPI -->
          <div class="kpi-card bkash-fund">
            <div class="kpi-header">
              <span class="kpi-title">বিকাশ ব্যালেন্স (01834093932)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-mobile-screen-button"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="bkash-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-bkash);"><i class="fa-solid fa-arrow-down"></i> মোট বিকাশ জমা: ৳<strong id="bkash-in-total">0</strong></span>
            </div>
          </div>

          <!-- Rocket Balance KPI -->
          <div class="kpi-card rocket-fund">
            <div class="kpi-header">
              <span class="kpi-title">রকেট ব্যালেন্স (018927170930)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-bolt"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="rocket-net-total">0</span></div>
            <div class="kpi-meta" style="gap: 10px;">
              <span style="color: var(--accent-rocket);"><i class="fa-solid fa-arrow-down"></i> মোট রকেট জমা: ৳<strong id="rocket-in-total">0</strong></span>
            </div>
          </div>

          <!-- Total Combined Vault KPI -->
          <div class="kpi-card total-vault">
            <div class="kpi-header">
              <span class="kpi-title">সর্বমোট চলতি তহবিল (Total Funds)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-vault"></i></div>
            </div>
            <div class="kpi-value">৳ <span id="grand-net-fund">0</span></div>
            <div class="kpi-meta" style="flex-wrap: wrap; gap: 8px;">
              <span style="color: var(--accent-green);"><i class="fa-solid fa-circle-plus"></i> মোট জমা: ৳<strong id="grand-gross-in">0</strong></span>
              <span style="color: var(--accent-red);"><i class="fa-solid fa-circle-minus"></i> মোট খরচ: ৳<strong id="grand-total-exp">0</strong></span>
              <span>• আজকের জমা: ৳<strong id="today-cash-collection" style="color: var(--accent-green);">0</strong></span>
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
              <input type="text" id="cash-search-input" class="search-input" placeholder="বিবরণ, উৎস, ট্রানজেকশন আইডি দিয়ে খুঁজুন..." oninput="filterCashbook()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="exportCashbookCSV()" title="ক্যাশ ও বিকাশ খাতা এক্সেল ডাউনলোড">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="ক্যাশ খাতা প্রিন্ট করুন">
                <i class="fa-solid fa-print"></i>
                <span>প্রিন্ট / PDF</span>
              </button>

              <button class="btn btn-success btn-sm" onclick="openCashModal('Cash', 'in')" title="ক্যাশ টাকা জমা এন্ট্রি">
                <i class="fa-solid fa-money-bill-wave"></i>
                <span>+ ক্যাশ জমা</span>
              </button>

              <button class="btn btn-primary btn-sm" onclick="openCashModal('bKash', 'in')" style="background: linear-gradient(135deg, #e2136e, #be0e5b); box-shadow: 0 4px 14px rgba(226, 19, 110, 0.4);" title="বিকাশ টাকা জমা এন্ট্রি">
                <i class="fa-solid fa-mobile-screen-button"></i>
                <span>+ বিকাশ জমা</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="openCashModal('Total Fund', 'out')" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" title="সর্বমোট চলতি তহবিল থেকে খরচ এন্ট্রি">
                <i class="fa-solid fa-arrow-up-from-bracket"></i>
                <span>- খরচ / ড্র</span>
              </button>
            </div>
          </div>

          <!-- Cashbook Filters -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setCashFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> সব লেনদেন <span class="count-tag" id="cash-filter-count-all">0</span>
              </button>
              <button class="filter-pill paid-pill" onclick="setCashFilter('in', this)">
                <i class="fa-solid fa-circle-down" style="color: var(--accent-green);"></i> শুধু জমা (In) <span class="count-tag" id="cash-filter-count-in">0</span>
              </button>
              <button class="filter-pill due-pill" onclick="setCashFilter('out', this)">
                <i class="fa-solid fa-circle-up" style="color: var(--accent-red);"></i> শুধু খরচ (Out) <span class="count-tag" id="cash-filter-count-out">0</span>
              </button>
              <button class="filter-pill" onclick="setCashFilter('Cash', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-money-bill-wave" style="color: var(--accent-green);"></i> নগদ ক্যাশ <span class="count-tag" id="cash-filter-count-cash">0</span>
              </button>
              <button class="filter-pill" onclick="setCashFilter('bKash', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-mobile-screen" style="color: var(--accent-bkash);"></i> বিকাশ <span class="count-tag" id="cash-filter-count-bkash">0</span>
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="cash-sort-select" class="select-input" onchange="filterCashbook()">
                <option value="date-desc">তারিখ: নতুন আগে</option>
                <option value="date-asc">তারিখ: পুরাতন আগে</option>
                <option value="amount-desc">টাকার অংক: বেশি আগে</option>
                <option value="amount-asc">টাকার অংক: কম আগে</option>
              </select>
            </div>
          </div>

        </div>
      </section>

      <!-- 3. Cash & bKash Master Transaction Table -->
      <section class="table-section">
        <div class="table-card">
          <div class="table-header-meta">
            <div class="table-title">
              <i class="fa-solid fa-cash-register" style="color: var(--blue-glow);"></i>
              <span>দৈনিক ক্যাশ ও বিকাশ খাতা (Daily Cash & bKash Register)</span>
            </div>
            <div class="table-sub-hint">
              <i class="fa-solid fa-cloud" style="color: #10b981;"></i>
              <span>ক্লাউড লাইভ সিঙ্ক: সকল ডিভাইসে রিয়েল-টাইমে আপডেট হবে</span>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="cashbook-ledger-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">তারিখ</th>
                  <th style="width: 130px;">মাধ্যম</th>
                  <th style="width: 110px;" class="text-center">ধরন</th>
                  <th>বিবরণ / উৎস / কার থেকে</th>
                  <th style="width: 130px;">রেফারেন্স / TrxID</th>
                  <th style="width: 120px;" class="text-right">জমা (In BDT)</th>
                  <th style="width: 120px;" class="text-right">খরচ (Out BDT)</th>
                  <th style="width: 90px;" class="text-center">অ্যাকশন</th>
                </tr>
              </thead>
              <tbody id="cashbook-table-body">
                <!-- Rows injected dynamically via renderCashbookTable() -->
              </tbody>
            </table>
          </div>

          <div id="cashbook-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-wallet"></i>
            <h3>কোনো ক্যাশ বা বিকাশ হিসাব নেই</h3>
            <p>নতুন ক্যাশ বা বিকাশ এন্ট্রি দিতে উপরে "+ ক্যাশ জমা" বা "+ বিকাশ জমা" বাটনে ক্লিক করুন।</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-cash-register -->

    <!-- ==========================================================================
         VIEW 3: EXPENSE TRACKER (দৈনিক ব্যবসা খরচ খাতা)
         ========================================================================== -->
    <div id="view-expense-tracker" style="display: none;">

      <!-- 1. Expense KPI Summary Cards -->
      <section class="summary-section">
        <div class="kpi-grid">

          <!-- Total Expense KPI -->
          <div class="kpi-card exp-total">
            <div class="kpi-header">
              <span class="kpi-title">সর্বমোট খরচ (Total Expenses)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-receipt"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-red);">৳ <span id="exp-total-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-chart-line" style="color: var(--accent-red);"></i>
              <span>মোট খরচ ভাউচার: <strong id="exp-total-count" style="color: var(--text-strong);">0</strong> টি</span>
            </div>
          </div>

          <!-- This Month Expense KPI -->
          <div class="kpi-card exp-month">
            <div class="kpi-header">
              <span class="kpi-title">চলতি মাসের খরচ (This Month)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-calendar-days"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-amber);">৳ <span id="exp-month-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-regular fa-calendar-check" style="color: var(--accent-amber);"></i>
              <span>বর্তমান চলতি মাসের মোট ব্যয়</span>
            </div>
          </div>

          <!-- Today Expense KPI -->
          <div class="kpi-card exp-today">
            <div class="kpi-header">
              <span class="kpi-title">আজকের মোট খরচ (Today)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-fire"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-rose);">৳ <span id="exp-today-amount">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-clock-rotate-left" style="color: var(--accent-rose);"></i>
              <span>আজকের দিনে ব্যয়িত টাকা</span>
            </div>
          </div>

          <!-- Top Category KPI -->
          <div class="kpi-card exp-top">
            <div class="kpi-header">
              <span class="kpi-title">শীর্ষ খরচের খাত (Top Category)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-chart-pie"></i></div>
            </div>
            <div class="kpi-value" style="font-size: 1.35rem; color: var(--accent-purple); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" id="exp-top-category">নেই</div>
            <div class="kpi-meta">
              <i class="fa-solid fa-tag" style="color: var(--accent-purple);"></i>
              <span>ব্যয়: ৳ <strong id="exp-top-category-amount" style="color: var(--text-strong);">0</strong></span>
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
              <input type="text" id="exp-search-input" class="search-input" placeholder="খরচের বিবরণ, খাত বা ভাউচার নং দিয়ে খুঁজুন..." oninput="filterExpenses()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="exportExpenseCSV()" title="খরচ খাতা এক্সেল ডাউনলোড">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="খরচ খাতা প্রিন্ট করুন">
                <i class="fa-solid fa-print"></i>
                <span>প্রিন্ট / PDF</span>
              </button>

              <button class="btn btn-sm" onclick="openExpenseModal()" style="background: linear-gradient(135deg, #ef4444, #dc2626); color: #ffffff; box-shadow: 0 4px 14px rgba(239, 68, 68, 0.4);" title="নতুন খরচ যোগ করুন">
                <i class="fa-solid fa-plus"></i>
                <span>+ নতুন খরচ যোগ করুন</span>
              </button>
            </div>
          </div>

          <!-- Expense Category & Source Filter Tabs -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setExpenseFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> সকল খরচ <span class="count-tag" id="exp-filter-count-all">0</span>
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('প্যাকেজিং', this)" style="border-color: rgba(59, 130, 246, 0.4);">
                <i class="fa-solid fa-box"></i> প্যাকেজিং
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('ডেলিভারি', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-truck-fast"></i> ডেলিভারি
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('মাল', this)" style="border-color: rgba(245, 158, 11, 0.4);">
                <i class="fa-solid fa-bag-shopping"></i> মাল ক্রয়
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('বুস্টিং', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-bullhorn"></i> বুস্টিং / বিজ্ঞাপন
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('Cash', this)">
                <i class="fa-solid fa-money-bill-wave" style="color: var(--accent-green);"></i> ক্যাশ থেকে
              </button>
              <button class="filter-pill" onclick="setExpenseFilter('bKash', this)">
                <i class="fa-solid fa-mobile-screen" style="color: var(--accent-bkash);"></i> বিকাশ থেকে
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="exp-sort-select" class="select-input" onchange="filterExpenses()">
                <option value="date-desc">তারিখ: নতুন আগে</option>
                <option value="date-asc">তারিখ: পুরাতন আগে</option>
                <option value="amount-desc">খরচের অংক: বেশি আগে</option>
                <option value="amount-asc">খরচের অংক: কম আগে</option>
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
              <span>অফসাইড এক্সপোর্টস - দৈনিক ব্যবসা খরচ খাতা (Expense Ledger)</span>
            </div>
            <div class="table-sub-hint">
              <i class="fa-solid fa-shield-check" style="color: #10b981;"></i>
              <span>ক্লাউড লাইভ সিঙ্ক: সকল খরচের হিসাব সুরক্ষিতভাবে সংরক্ষিত</span>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="expense-ledger-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">তারিখ</th>
                  <th style="width: 170px;">খরচের খাত</th>
                  <th>খরচের বিবরণ (কী বাবদ খরচ)</th>
                  <th style="width: 130px;">পরিশোধ মাধ্যম</th>
                  <th style="width: 130px;">ভাউচার / মেমো</th>
                  <th style="width: 130px;" class="text-right">পরিমাণ (BDT)</th>
                  <th style="width: 90px;" class="text-center">অ্যাকশন</th>
                </tr>
              </thead>
              <tbody id="expense-table-body">
                <!-- Rows injected dynamically via renderExpenseTable() -->
              </tbody>
            </table>
          </div>

          <div id="expense-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-receipt"></i>
            <h3>কোনো খরচের হিসাব পাওয়া যায়নি</h3>
            <p>নতুন খরচের এন্ট্রি দিতে উপরে "+ নতুন খরচ যোগ করুন" বাটনে ক্লিক করুন।</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-expense-tracker -->

    <!-- ==========================================================================
         VIEW 4: PARTNER FUND (৪ পার্টনারের শুক্রবারের জমা ও খরচ তহবিল)
         ========================================================================== -->
    <div id="view-partner-fund" style="display: none;">

      <!-- 1. Partner Fund KPI Summary Cards -->
      <section class="summary-section">
        <div class="kpi-grid">

          <!-- Total Fund Collected -->
          <div class="kpi-card partner-dep">
            <div class="kpi-header">
              <span class="kpi-title">মোট জমা তহবিল (Total Deposits)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-piggy-bank"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-purple);">৳ <span id="partner-kpi-total-deposit">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-coins" style="color: var(--accent-purple);"></i>
              <span>প্রতি শুক্রবার ২৫০৳ করে কিস্তি</span>
            </div>
          </div>

          <!-- Total Spent from Fund -->
          <div class="kpi-card partner-spent">
            <div class="kpi-header">
              <span class="kpi-title">ফান্ড থেকে মোট খরচ (Total Spent)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-money-bill-transfer"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-red);">৳ <span id="partner-kpi-total-spent">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-arrow-trend-down" style="color: var(--accent-red);"></i>
              <span>পার্টনার ফান্ড থেকে ব্যয়িত টাকা</span>
            </div>
          </div>

          <!-- Available Net Fund Balance -->
          <div class="kpi-card partner-bal">
            <div class="kpi-header">
              <span class="kpi-title">বর্তমান ফান্ড ব্যালেন্স (Net Balance)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-vault"></i></div>
            </div>
            <div class="kpi-value" style="color: var(--accent-green);">৳ <span id="partner-kpi-net-balance">0</span></div>
            <div class="kpi-meta">
              <i class="fa-solid fa-shield-halved" style="color: var(--accent-green);"></i>
              <span>মোট জমা - মোট খরচ = অবশিষ্ট ফান্ড</span>
            </div>
          </div>

          <!-- Friday Collection Status -->
          <div class="kpi-card partner-status">
            <div class="kpi-header">
              <span class="kpi-title">এই সপ্তাহের স্থিতি (Friday Status)</span>
              <div class="kpi-icon-wrap"><i class="fa-solid fa-calendar-check"></i></div>
            </div>
            <div class="kpi-value"><span id="partner-kpi-friday-status">0/4</span> <span style="font-size: 1rem; color: var(--text-muted); font-weight: normal;">জন দিয়েছেন</span></div>
            <div class="kpi-meta">
              <i class="fa-regular fa-clock" style="color: var(--accent-blue);"></i>
              <span id="partner-kpi-friday-date">বর্তমান সপ্তাহ</span>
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
                      <div class="partner-name">Ifty (ইফতি)</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-ifty" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="নাম্বার সেট / পরিবর্তন করুন">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-ifty">+ নাম্বার দিন</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-ifty" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>চলতি শুক্রবার: ২৫০৳ বাকি</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-ifty-total">৳ 0</div>
                <div class="partner-stat-sub">মোট জমা দিয়েছেন | শেষ জমা: <strong id="partner-stat-ifty-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Ifty')" style="flex: 1; border-color: rgba(59, 130, 246, 0.4); color: var(--accent-blue);">
                <i class="fa-solid fa-plus"></i> ২৫০৳ জমা
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-ifty" onclick="sendPartnerWhatsAppReminder('Ifty')" title="বৃহস্পতিবার WhatsApp রিমাইন্ডার পাঠান">
                <i class="fa-brands fa-whatsapp"></i> রিমাইন্ডার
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
                      <div class="partner-name">Ratul (রাতুল)</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-ratul" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="নাম্বার সেট / পরিবর্তন করুন">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-ratul">+ নাম্বার দিন</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-ratul" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>চলতি শুক্রবার: ২৫০৳ বাকি</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-ratul-total">৳ 0</div>
                <div class="partner-stat-sub">মোট জমা দিয়েছেন | শেষ জমা: <strong id="partner-stat-ratul-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Ratul')" style="flex: 1; border-color: rgba(16, 185, 129, 0.4); color: var(--accent-green);">
                <i class="fa-solid fa-plus"></i> ২৫০৳ জমা
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-ratul" onclick="sendPartnerWhatsAppReminder('Ratul')" title="বৃহস্পতিবার WhatsApp রিমাইন্ডার পাঠান">
                <i class="fa-brands fa-whatsapp"></i> রিমাইন্ডার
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
                      <div class="partner-name">Hasib (হাসিব)</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-hasib" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="নাম্বার সেট / পরিবর্তন করুন">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-hasib">+ নাম্বার দিন</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-hasib" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>চলতি শুক্রবার: ২৫০৳ বাকি</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-hasib-total">৳ 0</div>
                <div class="partner-stat-sub">মোট জমা দিয়েছেন | শেষ জমা: <strong id="partner-stat-hasib-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Hasib')" style="flex: 1; border-color: rgba(245, 158, 11, 0.4); color: var(--accent-amber);">
                <i class="fa-solid fa-plus"></i> ২৫০৳ জমা
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-hasib" onclick="sendPartnerWhatsAppReminder('Hasib')" title="বৃহস্পতিবার WhatsApp রিমাইন্ডার পাঠান">
                <i class="fa-brands fa-whatsapp"></i> রিমাইন্ডার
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
                      <div class="partner-name">Tanjir (তানজির)</div>
                      <div class="partner-role">Co-Founder / Partner</div>
                    </div>
                    <div id="partner-phone-display-tanjir" class="partner-phone-chip" onclick="openPartnerPhonesModal()" title="নাম্বার সেট / পরিবর্তন করুন">
                      <i class="fa-brands fa-whatsapp"></i> <span id="partner-phone-val-tanjir">+ নাম্বার দিন</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Friday Status Indicator -->
              <div id="partner-friday-badge-tanjir" class="partner-friday-status-pill due">
                <i class="fa-solid fa-clock"></i> <span>চলতি শুক্রবার: ২৫০৳ বাকি</span>
              </div>

              <div class="partner-stats">
                <div class="partner-stat-val" id="partner-stat-tanjir-total">৳ 0</div>
                <div class="partner-stat-sub">মোট জমা দিয়েছেন | শেষ জমা: <strong id="partner-stat-tanjir-last">-</strong></div>
              </div>
            </div>
            <div class="partner-card-actions">
              <button class="btn btn-outline btn-sm" onclick="openQuickPartnerDeposit('Tanjir')" style="flex: 1; border-color: rgba(226, 19, 110, 0.4); color: var(--accent-bkash);">
                <i class="fa-solid fa-plus"></i> ২৫০৳ জমা
              </button>
              <button class="btn-whatsapp-remind" id="partner-wa-btn-tanjir" onclick="sendPartnerWhatsAppReminder('Tanjir')" title="বৃহস্পতিবার WhatsApp রিমাইন্ডার পাঠান">
                <i class="fa-brands fa-whatsapp"></i> রিমাইন্ডার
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
              <input type="text" id="partner-search-input" class="search-input" placeholder="পার্টনারের নাম, বিবরণ, TrxID দিয়ে খুঁজুন..." oninput="filterPartnerFund()">
            </div>

            <div class="toolbar-actions">
              <button class="btn btn-outline btn-sm" onclick="openPartnerPhonesModal()" title="পার্টনারদের WhatsApp নাম্বার সেট করুন">
                <i class="fa-brands fa-whatsapp" style="color: #25D366;"></i>
                <span>WhatsApp নাম্বার</span>
              </button>

              <button class="btn btn-sm btn-whatsapp-remind" onclick="sendAllDueWhatsAppReminders()" title="যাদের চলতি শুক্রবারের ২৫০৳ বাকি তাদের সবাইকে রিমাইন্ডার পাঠান">
                <i class="fa-solid fa-paper-plane"></i>
                <span>বাকিদের রিমাইন্ডার</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="exportPartnerFundCSV()" title="তহবিল খাতা এক্সেল ডাউনলোড">
                <i class="fa-solid fa-file-excel" style="color: #10b981;"></i>
                <span>Excel (CSV)</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="window.print()" title="তহবিল হিসাব প্রিন্ট করুন">
                <i class="fa-solid fa-print"></i>
                <span>প্রিন্ট / PDF</span>
              </button>

              <button class="btn btn-sm" onclick="openPartnerModal('deposit')" style="background: linear-gradient(135deg, #8b5cf6, #7c3aed); color: #ffffff; box-shadow: 0 4px 14px rgba(139, 92, 246, 0.4);" title="শুক্রবারের ২৫০৳ জমা এন্ট্রি">
                <i class="fa-solid fa-circle-down"></i>
                <span>+ শুক্রবারের জমা এন্ট্রি</span>
              </button>

              <button class="btn btn-outline btn-sm" onclick="openPartnerModal('expense')" style="border-color: rgba(239, 68, 68, 0.5); color: var(--accent-red);" title="পার্টনার ফান্ড থেকে খরচ">
                <i class="fa-solid fa-circle-up"></i>
                <span>- ফান্ড থেকে খরচ</span>
              </button>
            </div>
          </div>

          <!-- Partner Filter Pills -->
          <div class="filter-tabs-row">
            <div class="status-filter-pills">
              <button class="filter-pill active" onclick="setPartnerFilter('all', this)">
                <i class="fa-solid fa-list-ul"></i> সকল লেনদেন <span class="count-tag" id="partner-filter-count-all">0</span>
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Ifty', this)" style="border-color: rgba(59, 130, 246, 0.4);">
                <i class="fa-solid fa-user-tie" style="color: var(--accent-blue);"></i> Ifte (ইফতি)
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Ratul', this)" style="border-color: rgba(16, 185, 129, 0.4);">
                <i class="fa-solid fa-user-astronaut" style="color: var(--accent-green);"></i> Ratul (রাতুল)
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Hasib', this)" style="border-color: rgba(245, 158, 11, 0.4);">
                <i class="fa-solid fa-user-ninja" style="color: var(--accent-amber);"></i> Hasib (হাসিব)
              </button>
              <button class="filter-pill" onclick="setPartnerFilter('Tanjir', this)" style="border-color: rgba(226, 19, 110, 0.4);">
                <i class="fa-solid fa-user-gear" style="color: var(--accent-bkash);"></i> Tanjir (তানজির)
              </button>
              <button class="filter-pill paid-pill" onclick="setPartnerFilter('deposit', this)">
                <i class="fa-solid fa-circle-down"></i> শুধু জমা
              </button>
              <button class="filter-pill due-pill" onclick="setPartnerFilter('expense', this)">
                <i class="fa-solid fa-circle-up"></i> শুধু খরচ
              </button>
            </div>

            <div class="filter-dropdowns">
              <select id="partner-sort-select" class="select-input" onchange="filterPartnerFund()">
                <option value="date-desc">তারিখ: নতুন আগে</option>
                <option value="date-asc">তারিখ: পুরাতন আগে</option>
                <option value="amount-desc">টাকা: বেশি আগে</option>
                <option value="amount-asc">টাকা: কম আগে</option>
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
              <span>৪ পার্টনারের শুক্রবারের জমা ও খরচ খাতা (4 Partners Fund Ledger)</span>
            </div>
            <div class="table-sub-hint">
              <i class="fa-solid fa-cloud" style="color: #10b981;"></i>
              <span>ক্লাউড লাইভ সিঙ্ক: চারজনই নিজ নিজ ফোন থেকে লাইভ দেখতে পারবেন</span>
            </div>
          </div>

          <div class="table-responsive">
            <table class="ledger-table" id="partner-fund-table">
              <thead>
                <tr>
                  <th style="width: 40px;" class="text-center">#</th>
                  <th style="width: 120px;">তারিখ</th>
                  <th style="width: 150px;">পার্টনার / খাত</th>
                  <th style="width: 120px;" class="text-center">ধরন</th>
                  <th style="width: 130px;">মাধ্যম</th>
                  <th>বিবরণ / নোটস</th>
                  <th style="width: 120px;" class="text-right">জমা (In BDT)</th>
                  <th style="width: 120px;" class="text-right">খরচ (Out BDT)</th>
                  <th style="width: 90px;" class="text-center">অ্যাকশন</th>
                </tr>
              </thead>
              <tbody id="partner-table-body">
                <!-- Rows injected dynamically via renderPartnerTable() -->
              </tbody>
            </table>
          </div>

          <div id="partner-empty-placeholder" class="empty-state" style="display: none;">
            <i class="fa-solid fa-handshake"></i>
            <h3>কোনো পার্টনার তহবিলের হিসাব নেই</h3>
            <p>নতুন জমা দিতে উপরে "+ শুক্রবারের জমা এন্ট্রি" বাটনে ক্লিক করুন।</p>
          </div>

        </div>
      </section>

    </div><!-- End of view-partner-fund -->


    <!-- ==========================================================================
         VIEW 5: OFFSIDE EXPORTS INVOICE GENERATOR (অর্ডার ইনভয়েস জেনারেটর)
         ========================================================================== -->
    <div id="view-invoice-generator" style="display: none;">

      <!-- Studio Top Header & Inner Navigation -->
      <div class="inv-studio-topbar">
        <div class="inv-studio-title">
          <i class="fa-solid fa-file-invoice-dollar"></i>
          <span>OFFSIDE EXPORTS — অর্ডার ইনভয়েস জেনারেটর (Invoice Studio)</span>
        </div>

        <div class="inv-subtabs">
          <button type="button" class="filter-pill active" id="inv-subbtn-builder" onclick="invSwitchSubTab('builder')">
            <i class="fa-solid fa-pen-ruler"></i> নতুন ইনভয়েস তৈরি ও প্রিভিউ
          </button>
          <button type="button" class="filter-pill" id="inv-subbtn-saved" onclick="invSwitchSubTab('saved')">
            <i class="fa-solid fa-folder-open"></i> সেভ করা ইনভয়েস <span class="count-tag" id="inv-saved-tab-count">0</span>
          </button>
          <button type="button" class="btn btn-outline btn-sm" onclick="switchMainTab('customer')" title="মূল খাতায় ফিরে যান">
            <i class="fa-solid fa-arrow-left"></i> খাতায় ফিরুন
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
                <h3 class="inv-card-title"><i class="fa-solid fa-user-tag"></i> কাস্টমার ও ইনভয়েস তথ্য</h3>
                <button type="button" class="btn btn-outline btn-sm" onclick="invRegenerateNumber()" title="নতুন ইনভয়েস নাম্বার তৈরি করুন">
                  <i class="fa-solid fa-arrows-rotate"></i> New #
                </button>
              </div>

              <div class="inv-form-row">
                <div class="form-group">
                  <label class="form-label">কাস্টমার নাম (Customer Name) <span class="req">*</span></label>
                  <input type="text" id="inv-cust-name" class="form-control" placeholder="যেমন: Rahim Ahmed" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">মোবাইল নাম্বার (Phone) <span class="req">*</span></label>
                  <input type="tel" id="inv-cust-phone" class="form-control" placeholder="যেমন: 01892717093" oninput="invHandleFieldChange()">
                </div>
              </div>

              <div class="form-group" style="margin-bottom: 12px;">
                <label class="form-label">ডেলিভারি ঠিকানা (Delivery Address) <span class="req">*</span></label>
                <textarea id="inv-cust-address" class="form-control" rows="2" placeholder="বাসা, রোড, এলাকা, জেলা (যেমন: House 12, Road 5, Dhanmondi, Dhaka)" oninput="invHandleFieldChange()"></textarea>
              </div>

              <div class="inv-form-row" style="margin-bottom: 0;">
                <div class="form-group">
                  <label class="form-label">ইনভয়েস নং (Invoice #)</label>
                  <input type="text" id="inv-number-input" class="form-control" value="OE-2026-1001" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">তারিখ (Invoice Date)</label>
                  <input type="date" id="inv-date-input" class="form-control" oninput="invHandleFieldChange()">
                </div>
                <div class="form-group">
                  <label class="form-label">ডেলিভারি জোন (Delivery Zone)</label>
                  <select id="inv-delivery-zone" class="form-control" onchange="invHandleZoneChange()">
                    <option value="60">Inside Dhaka (৳60)</option>
                    <option value="120">Outside Dhaka (৳120)</option>
                    <option value="100">Sub-Dhaka / Savar (৳100)</option>
                    <option value="0">Free Delivery (৳0)</option>
                    <option value="custom">Custom Amount</option>
                  </select>
                </div>
              </div>
            </div>

            <!-- 2. Products List -->
            <div class="inv-editor-card">
              <div class="inv-card-head">
                <h3 class="inv-card-title"><i class="fa-solid fa-shirt"></i> পণ্যের বিবরণ (Order Items)</h3>
                <button type="button" class="btn btn-primary btn-sm" onclick="invAddProductRow()">
                  <i class="fa-solid fa-plus"></i> পণ্য যোগ করুন
                </button>
              </div>

              <div style="font-size: 0.76rem; color: var(--text-muted);">কুইক অ্যাড (ক্লিক করলেই যুক্ত হবে):</div>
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
                <h3 class="inv-card-title"><i class="fa-solid fa-credit-card"></i> পেমেন্ট ও হিসাব</h3>
                <span style="font-size: 0.75rem; color: var(--gold-primary); font-weight: 700;">সকল হিসাব টাকায় (BDT ৳)</span>
              </div>

              <div class="inv-form-row">
                <div class="form-group">
                  <label class="form-label">ডেলিভারি চার্জ (৳)</label>
                  <input type="number" id="inv-fee-delivery" class="form-control" value="60" min="0" oninput="invHandleCalculations()">
                </div>
                <div class="form-group">
                  <label class="form-label">ডিসকাউন্ট (৳)</label>
                  <input type="number" id="inv-fee-discount" class="form-control" value="0" min="0" oninput="invHandleCalculations()">
                </div>
                <div class="form-group">
                  <label class="form-label">পরিশোধ / জমা (Paid ৳)</label>
                  <input type="number" id="inv-fee-paid" class="form-control" value="0" min="0" oninput="invHandleCalculations()">
                </div>
              </div>

              <div class="form-group" style="margin-bottom: 12px;">
                <label class="form-label">পেমেন্ট মাধ্যম (Payment Method)</label>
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
                <label class="form-label">পেমেন্ট স্ট্যাটাস (Payment Status)</label>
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
                  <span>সাবটোটাল (Items Subtotal):</span>
                  <span id="inv-form-calc-subtotal">৳ 0</span>
                </div>
                <div class="inv-calc-line">
                  <span>ডেলিভারি চার্জ (Delivery):</span>
                  <span id="inv-form-calc-delivery">+ ৳ 60</span>
                </div>
                <div class="inv-calc-line">
                  <span>ডিসকাউন্ট (Discount):</span>
                  <span id="inv-form-calc-discount" style="color: var(--accent-green);">- ৳ 0</span>
                </div>
                <div class="inv-calc-line total">
                  <span>সর্বমোট বিল (Total Amount):</span>
                  <span id="inv-form-calc-total" style="color: var(--accent-blue);">৳ 60</span>
                </div>
                <div class="inv-calc-line">
                  <span>পরিশোধিত (Paid Amount):</span>
                  <span id="inv-form-calc-paid" style="color: var(--accent-green);">৳ 0</span>
                </div>
                <div class="inv-calc-line due">
                  <span>বাকি আছে (Due Amount):</span>
                  <span id="inv-form-calc-due">৳ 60</span>
                </div>
              </div>

              <div class="inv-action-bar">
                <button type="button" class="btn btn-gold" onclick="invSaveCurrent(true)" title="Firebase ক্লাউড ডাটাবেজে সংরক্ষণ করুন">
                  <i class="fa-solid fa-floppy-disk"></i> ডাটাবেজে সেভ
                </button>
                <button type="button" class="btn btn-primary" onclick="invDownloadPDF()" title="A4 PDF ডাউনলোড করুন">
                  <i class="fa-solid fa-file-pdf"></i> PDF ডাউনলোড
                </button>
                <button type="button" class="btn btn-success" onclick="invDownloadPNG()" title="হাই-কোয়ালিটি PNG ছবি ডাউনলোড করুন">
                  <i class="fa-solid fa-image"></i> PNG ডাউনলোড
                </button>
                <button type="button" class="btn btn-outline" onclick="invPrintDoc()" title="A4 পেপারে প্রিন্ট করুন">
                  <i class="fa-solid fa-print"></i> প্রিন্ট
                </button>
                <button type="button" class="btn btn-whatsapp-remind" onclick="invShareWhatsApp()" title="কাস্টমারকে WhatsApp এ ইনভয়েস তথ্য পাঠান">
                  <i class="fa-brands fa-whatsapp"></i> WhatsApp-এ দিন
                </button>
                <button type="button" class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" onclick="invResetForm(true)" title="ফর্ম খালি করে নতুন ইনভয়েস শুরু করুন">
                  <i class="fa-solid fa-rotate-left"></i> রিসেট
                </button>
              </div>
            </div>

          </div>

          <!-- RIGHT: LIVE LUXURY A4 PREVIEW -->
          <div>
            <div class="inv-preview-sticky">
              <div class="inv-preview-controls">
                <div class="inv-preview-controls-title">
                  <i class="fa-solid fa-eye"></i> লাইভ A4 ইনভয়েস প্রিভিউ (Customer Copy)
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
                          <td class="val" id="inv-prev-delivery">+ ৳ 60</td>
                        </tr>
                        <tr id="inv-prev-discount-row" style="display: none;">
                          <td>Discount:</td>
                          <td class="val" id="inv-prev-discount" style="color: #059669;">- ৳ 0</td>
                        </tr>
                        <tr class="total-row">
                          <td>Total Amount:</td>
                          <td class="val" id="inv-prev-total">৳ 60</td>
                        </tr>
                        <tr>
                          <td>Paid Amount:</td>
                          <td class="val" id="inv-prev-paid" style="color: #059669;">৳ 0</td>
                        </tr>
                        <tr class="due-row">
                          <td>Due Amount:</td>
                          <td class="val" id="inv-prev-due">৳ 60</td>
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
                <span class="kpi-title">মোট সেভ ইনভয়েস (Total Invoices)</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-file-invoice"></i></div>
              </div>
              <div class="kpi-value"><span id="inv-kpi-count">0</span> <span style="font-size: 1rem; color: var(--text-muted); font-weight: normal;">টি</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-cloud" style="color: var(--accent-green);"></i> <span>ক্লাউড ডাটাবেজে সংরক্ষিত</span></div>
            </div>

            <div class="kpi-card clients">
              <div class="kpi-header">
                <span class="kpi-title">মোট ইনভয়েস বিল (Total Value)</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-coins"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-total">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-bag-shopping"></i> <span>সব ইনভয়েসের সমন্বিত মূল্য</span></div>
            </div>

            <div class="kpi-card received">
              <div class="kpi-header">
                <span class="kpi-title">মোট আদায় (Total Paid)</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-circle-check"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-paid">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-wallet" style="color: var(--accent-green);"></i> <span>ইনভয়েস বাবদ জমা টাকা</span></div>
            </div>

            <div class="kpi-card due">
              <div class="kpi-header">
                <span class="kpi-title">মোট বাকি (Total Due)</span>
                <div class="kpi-icon-wrap"><i class="fa-solid fa-clock"></i></div>
              </div>
              <div class="kpi-value">৳ <span id="inv-kpi-due">0</span></div>
              <div class="kpi-meta"><i class="fa-solid fa-truck-ramp-box" style="color: var(--accent-red);"></i> <span>COD বা ডেলিভারি বাকি</span></div>
            </div>
          </div>
        </section>

        <!-- Saved Invoices Toolbar & Table -->
        <section class="toolbar-section">
          <div class="toolbar-card">
            <div class="toolbar-top-row">
              <div class="search-input-wrap">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="inv-saved-search" class="search-input" placeholder="ইনভয়েস নং, কাস্টমার নাম, ফোন বা ঠিকানা দিয়ে খুঁজুন..." oninput="invRenderSavedTable()">
              </div>
              <div class="toolbar-actions">
                <button type="button" class="btn btn-outline btn-sm" onclick="invExportSavedJSON()">
                  <i class="fa-solid fa-download" style="color: var(--accent-blue);"></i> Backup JSON
                </button>
                <button type="button" class="btn btn-primary btn-sm" onclick="invResetForm(false); invSwitchSubTab('builder');">
                  <i class="fa-solid fa-plus"></i> + নতুন ইনভয়েস
                </button>
              </div>
            </div>

            <div class="filter-tabs-row">
              <div class="status-filter-pills">
                <button type="button" class="filter-pill active" onclick="invSetSavedFilter('all', this)">সব ইনভয়েস</button>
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
                <span>অফসাইড এক্সপোর্টস — সেভ করা ইনভয়েস ডাটাবেজ (Saved Invoices)</span>
              </div>
              <div class="table-sub-hint">
                <i class="fa-solid fa-cloud" style="color: var(--accent-green);"></i>
                <span>সকল ডিভাইস থেকে ইনভয়েস দেখা, এডিট ও ডাউনলোড করা যাবে</span>
              </div>
            </div>

            <div class="table-responsive">
              <table class="ledger-table">
                <thead>
                  <tr>
                    <th style="width: 40px;" class="text-center">#</th>
                    <th>ইনভয়েস নং</th>
                    <th>তারিখ</th>
                    <th>কাস্টমার ও ফোন</th>
                    <th>পণ্য / জোন</th>
                    <th class="text-right">মোট বিল</th>
                    <th class="text-right">পেইড</th>
                    <th class="text-right">বাকি (Due)</th>
                    <th class="text-center">স্ট্যাটাস</th>
                    <th class="text-center">অ্যাকশন</th>
                  </tr>
                </thead>
                <tbody id="inv-saved-table-body"></tbody>
              </table>
            </div>

            <div id="inv-saved-empty" class="empty-state" style="display: none;">
              <i class="fa-solid fa-file-circle-question"></i>
              <h3>কোনো সেভ করা ইনভয়েস পাওয়া যায়নি</h3>
              <p>নতুন ইনভয়েস তৈরি করে "ডাটাবেজে সেভ" বাটনে ক্লিক করুন।</p>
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
          <span>কাস্টমার হিসাব যোগ / পরিবর্তন</span>
        </h3>
        <button class="modal-close-btn" onclick="closeRecordModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="record-form" onsubmit="handleRecordFormSubmit(event)">
          <input type="hidden" id="form-record-id">

          <div class="form-grid">

            <!-- Client Name -->
            <div class="form-group full-width">
              <label class="form-label">কাস্টমারের নাম (Client Name) <span class="req">*</span></label>
              <input type="text" id="form-client-name" class="form-control" placeholder="যেমন: Mehedy Vai, Jagadeesh, Aziz..." required>
            </div>

            <!-- Phone Number -->
            <div class="form-group">
              <label class="form-label">মোবাইল / WhatsApp নং</label>
              <input type="tel" id="form-phone" class="form-control" placeholder="যেমন: 018XXXXXXXX">
            </div>

            <!-- Order / Invoice No -->
            <div class="form-group">
              <label class="form-label">ইনভয়েস / অর্ডার নং</label>
              <input type="text" id="form-invoice-no" class="form-control" placeholder="যেমন: INV-027">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">তারিখ (Date) <span class="req">*</span></label>
              <input type="date" id="form-date" class="form-control" required>
            </div>

            <!-- Payment Method -->
            <div class="form-group">
              <label class="form-label">পেমেন্ট মেথড</label>
              <select id="form-payment-method" class="form-control">
                <option value="">-- নির্বাচন করুন --</option>
                <option value="bKash">bKash (01834093932)</option>
                <option value="Rocket">Rocket (018927170930)</option>
                <option value="Cash">Cash (নগদ)</option>
                <option value="Nagad">Nagad</option>
                <option value="Bank">Bank Transfer</option>
              </select>
            </div>

            <!-- Total Bill -->
            <div class="form-group">
              <label class="form-label">মোট বিল (Total Bill BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="0" id="form-total-bill" class="form-control" placeholder="0" oninput="calculateModalDue()" required>
            </div>

            <!-- Amount Received -->
            <div class="form-group">
              <label class="form-label">জমা দেওয়া টাকা (Received BDT)</label>
              <input type="number" step="any" min="0" id="form-amount-received" class="form-control" placeholder="0" oninput="calculateModalDue()">
            </div>

            <!-- Auto Calculation Callout -->
            <div class="calculation-callout">
              <div class="calc-item">
                <span class="calc-label">মোট বিল</span>
                <span class="calc-value" id="calc-preview-bill">৳ 0</span>
              </div>
              <div class="calc-item">
                <span class="calc-label">জমা হয়েছে</span>
                <span class="calc-value" id="calc-preview-received" style="color: var(--accent-green);">৳ 0</span>
              </div>
              <div class="calc-item">
                <span class="calc-label">বাকি থাকবে (Due)</span>
                <span class="calc-value due-highlight" id="calc-preview-due">৳ 0</span>
              </div>
            </div>

            <!-- Expected Payment Date -->
            <div class="form-group">
              <label class="form-label">বাকি পরিশোধের সম্ভাব্য তারিখ</label>
              <input type="date" id="form-expected-date" class="form-control">
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">নোটস / বিস্তারিত বিবরণ</label>
              <textarea id="form-notes" class="form-control" rows="2" placeholder="অর্ডারের বিবরণ, ট্রানজেকশন আইডি বা অন্য যেকোনো মন্তব্য..."></textarea>
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeRecordModal()">বাতিল</button>
            <button type="submit" class="btn btn-success" id="record-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>ডাটাবেজে সেভ করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL 2: QUICK PAY (টাকা জমা নেওয়ার পপআপ)
       ========================================================================== -->
  <div class="modal-overlay" id="quick-pay-modal">
    <div class="modal-box" style="max-width: 440px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-solid fa-hand-holding-dollar" style="color: var(--accent-green);"></i>
          <span>টাকা জমা নিন (Add Payment)</span>
        </h3>
        <button class="modal-close-btn" onclick="closeQuickPayModal()">&times;</button>
      </div>

      <div class="modal-body">
        <input type="hidden" id="qp-record-id">

        <div class="quick-pay-card">
          <div class="qp-row">
            <span>কাস্টমার:</span>
            <strong id="qp-client-name">-</strong>
          </div>
          <div class="qp-row">
            <span>মোট বিল:</span>
            <strong id="qp-total-bill">৳ 0</strong>
          </div>
          <div class="qp-row">
            <span>আগে জমা ছিল:</span>
            <strong id="qp-amount-received" style="color: var(--accent-green);">৳ 0</strong>
          </div>
          <div class="qp-row" style="border-top: 1px dashed rgba(255,255,255,0.1); padding-top: 6px; margin-top: 4px;">
            <span>বর্তমান বাকি:</span>
            <strong id="qp-current-due" style="color: var(--accent-red); font-size: 1.05rem;">৳ 0</strong>
          </div>
        </div>

        <form id="quick-pay-form" onsubmit="handleQuickPaySubmit(event)">
          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">এখন কত টাকা জমা দিলেন? (BDT) <span class="req">*</span></label>
            <input type="number" step="any" min="1" id="qp-payment-amount" class="form-control" placeholder="যেমন: 500" required style="font-size: 1.1rem; font-weight: 700; color: var(--accent-green);">
          </div>

          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">পেমেন্ট মেথড</label>
            <select id="qp-payment-method" class="form-control">
              <option value="bKash">bKash (01834093932)</option>
              <option value="Rocket">Rocket (018927170930)</option>
              <option value="Cash">Cash (নগদ)</option>
              <option value="Nagad">Nagad</option>
              <option value="Bank">Bank Transfer</option>
            </select>
          </div>

          <div class="form-group" style="margin-bottom: 14px;">
            <label class="form-label">নোট (TrxID / তারিখ)</label>
            <input type="text" id="qp-notes" class="form-control" placeholder="যেমন: TrxID: 9X82...">
          </div>

          <div class="modal-footer" style="padding: 12px 0 0 0; background: transparent;">
            <button type="button" class="btn btn-outline" onclick="closeQuickPayModal()">বাতিল</button>
            <button type="submit" class="btn btn-success">
              <i class="fa-solid fa-check"></i>
              <span>জমা সম্পন্ন করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL 3: MONEY RECEIPT & INVOICE PRINT VIEW
       ========================================================================== -->
  <div class="modal-overlay" id="receipt-modal">
    <div class="modal-box" style="max-width: 480px; background: #ffffff;">
      <div class="modal-header" style="background: #ffffff; border-bottom: 1px solid #e2e8f0;">
        <h3 class="modal-title" style="color: #0f172a;">
          <i class="fa-solid fa-receipt" style="color: #2563eb;"></i>
          <span>কাস্টমার মানি রসিদ (Receipt)</span>
        </h3>
        <button class="modal-close-btn" style="color: #64748b;" onclick="closeReceiptModal()">&times;</button>
      </div>

      <div class="modal-body" id="printable-receipt-content" style="padding: 20px;">
        <div class="receipt-container">
          <div class="receipt-header">
            <h2>OFFSIDE EXPORTS</h2>
            <div style="font-size: 0.72rem; color: #64748b; font-weight: 600;">ESTD 2026 • WEAR CONFIDENCE</div>
            <div class="receipt-contacts">
              <div><strong>bKash:</strong> 01834093932 | <strong>Rocket:</strong> 018927170930</div>
              <div><strong>WhatsApp:</strong> 01892717093 | Facebook: Offside Exports</div>
            </div>
          </div>

          <table class="receipt-table">
            <tr>
              <td><strong>রসিদ / অর্ডার নং:</strong></td>
              <td class="text-right" id="rcpt-inv-no">-</td>
            </tr>
            <tr>
              <td><strong>তারিখ:</strong></td>
              <td class="text-right" id="rcpt-date">-</td>
            </tr>
            <tr>
              <td><strong>কাস্টমার নাম:</strong></td>
              <td class="text-right" id="rcpt-client-name">-</td>
            </tr>
            <tr>
              <td><strong>মোট বিল:</strong></td>
              <td class="text-right" style="font-weight: 700;" id="rcpt-bill">৳ 0</td>
            </tr>
            <tr>
              <td><strong>পরিশোধ / জমা:</strong></td>
              <td class="text-right" style="font-weight: 700; color: #16a34a;" id="rcpt-received">৳ 0</td>
            </tr>
            <tr class="receipt-total-row">
              <td style="padding-top: 10px;"><strong>অবশিষ্ট বাকি (Due):</strong></td>
              <td class="text-right" style="padding-top: 10px; color: #dc2626; font-size: 1.1rem;" id="rcpt-due">৳ 0</td>
            </tr>
            <tr>
              <td><strong>পেমেন্ট মাধ্যম:</strong></td>
              <td class="text-right" id="rcpt-method">-</td>
            </tr>
            <tr>
              <td><strong>মন্তব্য / নোট:</strong></td>
              <td class="text-right" id="rcpt-notes">-</td>
            </tr>
          </table>

          <div style="text-align: center; font-size: 0.75rem; color: #64748b; margin-top: 18px; border-top: 1px solid #f1f5f9; padding-top: 12px;">
            আমাদের সাথে থাকার জন্য ধন্যবাদ! ❤️ Offside Exports
          </div>
        </div>
      </div>

      <div class="modal-footer" style="background: #ffffff; border-top: 1px solid #e2e8f0;">
        <button class="btn btn-outline btn-sm" style="color: #0f172a; border-color: #cbd5e1;" onclick="closeReceiptModal()">বন্ধ করুন</button>
        <button class="btn btn-primary btn-sm" onclick="printReceiptDirectly()">
          <i class="fa-solid fa-print"></i>
          <span>প্রিন্ট রসিদ</span>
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
          <span>ডাটাবেজ ব্যাকআপ ও সুরক্ষা</span>
        </h3>
        <button class="modal-close-btn" onclick="closeBackupModal()">&times;</button>
      </div>

      <div class="modal-body">
        <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 16px;">
          আপনার ডাটাবেজের সকল কাস্টমার, অর্ডার এবং পেমেন্টের হিসাব ১০০% সুরক্ষিত রাখতে যেকোনো সময় ব্যাকআপ ডাউনলোড করে রাখতে পারেন।
        </p>

        <div style="display: flex; flex-direction: column; gap: 12px;">
          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--text-strong);">JSON ব্যাকআপ ফাইল</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">সম্পূর্ণ ডাটাবেজ এক ক্লিকে ডাউনলোড করুন</div>
            </div>
            <button class="btn btn-primary btn-sm" onclick="downloadJSONBackup()">
              <i class="fa-solid fa-download"></i> ব্যাকআপ নিন
            </button>
          </div>

          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--text-strong);">Excel / CSV স্প্রেডশীট</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">Google Sheets বা Excel এ খোলার উপযোগী ফাইল</div>
            </div>
            <button class="btn btn-success btn-sm" onclick="exportToExcelCSV()">
              <i class="fa-solid fa-file-excel"></i> এক্সেল ফাইল
            </button>
          </div>

          <div style="background: var(--bg-card); padding: 14px; border-radius: var(--radius-md); border: 1px solid var(--border-subtle);">
            <strong style="font-size: 0.9rem; color: var(--text-strong); display: block; margin-bottom: 6px;">ব্যাকআপ থেকে ডাটা ফিরিয়ে আনুন (Restore)</strong>
            <div style="font-size: 0.76rem; color: var(--text-muted); margin-bottom: 10px;">পূর্বে সেভ করা JSON ব্যাকআপ ফাইল নির্বাচন করুন:</div>
            <input type="file" id="restore-file-input" accept=".json" class="form-control" style="padding: 6px;" onchange="handleRestoreFile(event)">
          </div>

          <div style="background: rgba(239, 68, 68, 0.08); padding: 14px; border-radius: var(--radius-md); border: 1px solid rgba(239, 68, 68, 0.25); display: flex; align-items: center; justify-content: space-between;">
            <div>
              <strong style="font-size: 0.9rem; color: var(--accent-red);">সব হিসাব মুছে ফেলার অপশন</strong>
              <div style="font-size: 0.76rem; color: var(--text-muted);">প্রয়োজনে সম্পূর্ণ ডাটাবেজ খালি করে নতুন করে শুরু করুন</div>
            </div>
            <button class="btn btn-outline btn-sm" style="border-color: rgba(239, 68, 68, 0.4); color: var(--accent-red);" onclick="clearAllRecords()">
              <i class="fa-solid fa-trash-can"></i> সব হিসাব মুছুন
            </button>
          </div>
        </div>

      </div>

      <div class="modal-footer">
        <button class="btn btn-outline" onclick="closeBackupModal()">বন্ধ করুন</button>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: CASH & BKASH ENTRY (ক্যাশ ও বিকাশ জমা/খরচ এন্ট্রি)
       ========================================================================== -->
  <div class="modal-overlay" id="cash-entry-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="cash-modal-title">
          <i class="fa-solid fa-money-bill-transfer" style="color: var(--blue-glow);"></i>
          <span>ক্যাশ / বিকাশ হিসাব এন্ট্রি</span>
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
                  <span>টাকা জমা / আসলো (Inflow)</span>
                </label>
              </div>

              <div class="type-option-wrapper">
                <input type="radio" name="cash-type" id="type-out-radio" value="out" class="type-option-input" onchange="updateCashModalTheme()">
                <label for="type-out-radio" class="type-option-label type-out">
                  <i class="fa-solid fa-circle-up"></i>
                  <span>টাকা খরচ / গেলো (Expense)</span>
                </label>
              </div>
            </div>

            <div id="cash-expense-info-banner" style="display: none; grid-column: span 2; background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: var(--radius-sm); padding: 10px 12px; font-size: 0.8rem; color: var(--accent-red);">
              <i class="fa-solid fa-circle-info"></i> এই খরচটি ক্যাশ বা বিকাশের আলাদা ব্যালেন্স থেকে না কেটে সরাসরি <strong>"সর্বমোট চলতি তহবিল (Total Funds)"</strong> থেকে বাদ যাবে।
            </div>

            <!-- Payment Account / Channel -->
            <div class="form-group">
              <label class="form-label">পেমেন্ট মাধ্যম (Account) <span class="req">*</span></label>
              <select id="cash-form-account" class="form-control" required>
                <option value="Cash">💵 Cash (নগদ ক্যাশ)</option>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">🏦 Bank Transfer</option>
                <option value="Total Fund">💰 Total Fund (সর্বমোট তহবিল)</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">টাকার পরিমাণ (Amount BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="cash-form-amount" class="form-control" placeholder="0.00" required style="font-size: 1.1rem; font-weight: 700; color: var(--accent-green);">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">তারিখ (Date) <span class="req">*</span></label>
              <input type="date" id="cash-form-date" class="form-control" required>
            </div>

            <!-- Reference / TrxID -->
            <div class="form-group">
              <label class="form-label">রেফারেন্স / TrxID / মেমো নং</label>
              <input type="text" id="cash-form-ref" class="form-control" placeholder="যেমন: TRX92834, MEMO-10">
            </div>

            <!-- Source / Purpose -->
            <div class="form-group full-width">
              <label class="form-label">কার কাছ থেকে আসলো / কিসের খরচ (Source / Purpose) <span class="req">*</span></label>
              <input type="text" id="cash-form-source" class="form-control" placeholder="যেমন: আজকের দোকানের বিক্রি, কাস্টমার পেমেন্ট, অফিস খরচ, পরিবহন..." required>
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">অতিরিক্ত বিবরণ / নোটস</label>
              <textarea id="cash-form-notes" class="form-control" rows="2" placeholder="অন্য কোনো বিস্তারিত তথ্য থাকলে লিখুন..."></textarea>
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeCashModal()">বাতিল</button>
            <button type="submit" class="btn btn-success" id="cash-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>হিসাব সেভ করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: EXPENSE ENTRY (ব্যবসা খরচ এন্ট্রি)
       ========================================================================== -->
  <div class="modal-overlay" id="expense-entry-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="expense-modal-title">
          <i class="fa-solid fa-receipt" style="color: #f87171;"></i>
          <span>দৈনিক খরচ হিসাব এন্ট্রি (Add Expense)</span>
        </h3>
        <button class="modal-close-btn" onclick="closeExpenseModal()">&times;</button>
      </div>

      <div class="modal-body">
        <form id="expense-entry-form" onsubmit="handleExpenseFormSubmit(event)">
          <input type="hidden" id="exp-form-id">

          <div class="form-grid">

            <!-- Category -->
            <div class="form-group full-width">
              <label class="form-label">খরচের খাত / ক্যাটাগরি (Category) <span class="req">*</span></label>
              <select id="exp-form-category" class="form-control" required>
                <option value="📦 প্যাকেজিং ও পলি">📦 প্যাকেজিং ও পলি ব্যাগ</option>
                <option value="🚚 ডেলিভারি চার্জ">🚚 ডেলিভারি ও কুরিয়ার চার্জ</option>
                <option value="🛍️ মাল / কাপড় ক্রয়">🛍️ মাল / কাপড় / ফেব্রিক ক্রয়</option>
                <option value="📢 ফেসবুক পেজ বুস্টিং">📢 ফেসবুক পেজ বুস্টিং ও বিজ্ঞাপন</option>
                <option value="🏢 দোকান / অফিস ভাড়া">🏢 দোকান / অফিস / গোডাউন ভাড়া</option>
                <option value="💡 বিদ্যুৎ ও ইন্টারনেট">💡 বিদ্যুৎ, গ্যাস ও ওয়াইফাই বিল</option>
                <option value="👥 স্টাফ বেতন ও মজুরি">👥 স্টাফ বেতন ও মজুরি</option>
                <option value="☕ চা-নাস্তা ও আপ্যায়ন">☕ চা-নাস্তা ও আপ্যায়ন</option>
                <option value="🏷️ ট্যাগ ও প্রিন্টিং">🏷️ ট্যাগ, লেবেল ও প্রিন্টিং</option>
                <option value="📝 অন্যান্য খরচ">📝 অন্যান্য প্রয়োজনীয় খরচ</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">খরচের পরিমাণ (Amount BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="exp-form-amount" class="form-control" placeholder="0.00" required style="font-size: 1.15rem; font-weight: 700; color: var(--accent-red);">
            </div>

            <!-- Date -->
            <div class="form-group">
              <label class="form-label">তারিখ (Date) <span class="req">*</span></label>
              <input type="date" id="exp-form-date" class="form-control" required>
            </div>

            <!-- Paid From Account -->
            <div class="form-group">
              <label class="form-label">পরিশোধ মাধ্যম (Paid From) <span class="req">*</span></label>
              <select id="exp-form-account" class="form-control" required>
                <option value="Total Fund">💰 Total Fund (সর্বমোট তহবিল থেকে)</option>
                <option value="Cash">💵 Cash (নগদ ক্যাশ)</option>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">🏦 Bank / Other (ব্যাংক)</option>
              </select>
            </div>

            <!-- Voucher / Memo No -->
            <div class="form-group">
              <label class="form-label">ভাউচার / মেমো নং (ঐচ্ছিক)</label>
              <input type="text" id="exp-form-voucher" class="form-control" placeholder="যেমন: VOUCH-01, MEMO-99">
            </div>

            <!-- Description -->
            <div class="form-group full-width">
              <label class="form-label">কী বাবদ খরচ হয়েছে (Description / Details) <span class="req">*</span></label>
              <input type="text" id="exp-form-desc" class="form-control" placeholder="যেমন: ২০০০ পিস পলি ব্যাগ ক্রয়, রেডেক্স কুরিয়ার চার্জ, ১০ ডলার বুস্টিং বিল..." required>
            </div>

            <!-- Notes -->
            <div class="form-group full-width">
              <label class="form-label">অতিরিক্ত বিবরণ / নোটস</label>
              <textarea id="exp-form-notes" class="form-control" rows="2" placeholder="অন্য কোনো মন্তব্য বা ট্রানজেকশন আইডি থাকলে লিখুন..."></textarea>
            </div>

            <div style="grid-column: span 2; background: rgba(37, 99, 235, 0.08); border: 1px solid rgba(37, 99, 235, 0.25); border-radius: var(--radius-sm); padding: 10px 12px; font-size: 0.78rem; color: var(--text-muted);">
              <i class="fa-solid fa-circle-info" style="color: var(--accent-blue);"></i> এই খরচটি স্বয়ংক্রিয়ভাবে ক্যাশ ও বিকাশ খাতার <strong>"সর্বমোট চলতি তহবিল (Total Funds)"</strong> থেকে বাদ যাবে (ক্যাশ ও বিকাশের আলাদা ব্যালেন্স অপরিবর্তিত থাকবে)।
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closeExpenseModal()">বাতিল</button>
            <button type="submit" class="btn" id="exp-save-btn" style="background: linear-gradient(135deg, #ef4444, #dc2626); color: #ffffff;">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>খরচ সেভ করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: PARTNER FUND DEPOSIT & EXPENSE (পার্টনারদের শুক্রবারের জমা ও খরচ এন্ট্রি)
       ========================================================================== -->
  <div class="modal-overlay" id="partner-fund-modal">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title" id="partner-modal-title">
          <i class="fa-solid fa-handshake" style="color: var(--accent-purple);"></i>
          <span>৪ পার্টনারের শুক্রবারের জমা / খরচ এন্ট্রি</span>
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
                  <span>শুক্রবার ২৫০৳ জমা (Deposit)</span>
                </label>
              </div>

              <div class="type-option-wrapper">
                <input type="radio" name="partner-trans-type" id="partner-type-exp" value="expense" class="type-option-input" onchange="updatePartnerModalTheme()">
                <label for="partner-type-exp" class="type-option-label type-out">
                  <i class="fa-solid fa-circle-up"></i>
                  <span>ফান্ড থেকে খরচ (Fund Expense)</span>
                </label>
              </div>
            </div>

            <!-- Partner Selection -->
            <div class="form-group" id="partner-select-wrap">
              <label class="form-label">পার্টনারের নাম (Partner Name) <span class="req">*</span></label>
              <select id="partner-form-name" class="form-control" required>
                <option value="Ifty">👤 Ifty (ইফতি)</option>
                <option value="Ratul">👤 Ratul (রাতুল)</option>
                <option value="Hasib">👤 Hasib (হাসিব)</option>
                <option value="Tanjir">👤 Tanjir (তানজির)</option>
                <option value="Shared Fund">🤝 সার্বজনীন পার্টনার ফান্ড</option>
              </select>
            </div>

            <!-- Payment Method -->
            <div class="form-group">
              <label class="form-label">পেমেন্ট মাধ্যম (Method) <span class="req">*</span></label>
              <select id="partner-form-method" class="form-control" required>
                <option value="bKash">📱 bKash (01834093932)</option>
                <option value="Cash">💵 Cash (নগদ ক্যাশ)</option>
                <option value="Rocket">🚀 Rocket (018927170930)</option>
                <option value="Bank">🏦 Bank Transfer</option>
              </select>
            </div>

            <!-- Amount -->
            <div class="form-group">
              <label class="form-label">টাকার পরিমাণ (Amount BDT) <span class="req">*</span></label>
              <input type="number" step="any" min="1" id="partner-form-amount" class="form-control" value="250" required style="font-size: 1.15rem; font-weight: 700; color: var(--accent-green);">
            </div>

            <!-- Date (Strictly Friday-Only Dropdown for Deposit, Standard Date for Expense) -->
            <div class="form-group" id="partner-date-group">
              <label class="form-label" id="partner-date-label">শুক্রবার জমার তারিখ (Friday Date) <span class="req">*</span></label>
              <select id="partner-form-friday-select" class="form-control" style="font-weight: 600; color: var(--accent-purple); background: var(--bg-input); cursor: pointer;">
                <!-- Populated dynamically with Fridays only! -->
              </select>
              <input type="date" id="partner-form-date" class="form-control" style="display: none;">
            </div>

            <!-- Description / Note -->
            <div class="form-group full-width">
              <label class="form-label">বিবরণ / নোটস (Description)</label>
              <input type="text" id="partner-form-desc" class="form-control" placeholder="যেমন: শুক্রবার ২৫০ টাকা জমা, অফিস চা-নাস্তা খরচ...">
            </div>

          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-outline" onclick="closePartnerModal()">বাতিল</button>
            <button type="submit" class="btn btn-success" id="partner-save-btn">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>হিসাব সেভ করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       MODAL: PARTNER WHATSAPP PHONES SETUP (পার্টনারদের WhatsApp নাম্বার সেটআপ)
       ========================================================================== -->
  <div class="modal-overlay" id="partner-phones-modal">
    <div class="modal-box" style="max-width: 480px;">
      <div class="modal-header">
        <h3 class="modal-title">
          <i class="fa-brands fa-whatsapp" style="color: #25D366;"></i>
          <span>পার্টনারদের WhatsApp নাম্বার সেটআপ</span>
        </h3>
        <button class="modal-close-btn" onclick="closePartnerPhonesModal()">&times;</button>
      </div>

      <div class="modal-body">
        <p style="color: var(--text-muted); font-size: 0.86rem; margin-bottom: 16px; line-height: 1.5;">
          প্রতি বৃহস্পতিবার স্বয়ংক্রিয়ভাবে এবং ১-ক্লিকে শুক্রবারের ২৫০৳ তহবিল জমার রিমাইন্ডার পাঠানোর জন্য ৪ পার্টনারের WhatsApp নাম্বার দিন:
        </p>

        <form id="partner-phones-form" onsubmit="handleSavePartnerPhones(event)">
          <div class="form-grid" style="grid-template-columns: 1fr; gap: 12px;">

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-tie" style="color: var(--accent-blue);"></i> Ifty (ইফতি) WhatsApp নাম্বার
              </label>
              <input type="tel" id="input-phone-ifty" class="form-control" placeholder="018XXXXXXXX বা 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-astronaut" style="color: var(--accent-green);"></i> Ratul (রাতুল) WhatsApp নাম্বার
              </label>
              <input type="tel" id="input-phone-ratul" class="form-control" placeholder="018XXXXXXXX বা 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-ninja" style="color: var(--accent-amber);"></i> Hasib (হাসিব) WhatsApp নাম্বার
              </label>
              <input type="tel" id="input-phone-hasib" class="form-control" placeholder="018XXXXXXXX বা 017XXXXXXXX">
            </div>

            <div class="form-group">
              <label class="form-label">
                <i class="fa-solid fa-user-gear" style="color: var(--accent-bkash);"></i> Tanjir (তানজির) WhatsApp নাম্বার
              </label>
              <input type="tel" id="input-phone-tanjir" class="form-control" placeholder="018XXXXXXXX বা 017XXXXXXXX">
            </div>

          </div>

          <div class="modal-footer" style="margin-top: 20px;">
            <button type="button" class="btn btn-outline" onclick="closePartnerPhonesModal()">বাতিল</button>
            <button type="submit" class="btn btn-success" style="background: #25D366; border: none;">
              <i class="fa-solid fa-floppy-disk"></i>
              <span>নাম্বারগুলো সেভ করুন</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- Toast Container -->
  <div class="toast-container" id="toast-box"></div>

  <!-- Firebase App and Realtime Database SDKs (v9 Compat) -->
  <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-app-compat.js"></script>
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

    let rtdb = null;
    let isCloudSynced = false;

    try {
      if (typeof firebase !== "undefined") {
        if (!firebase.apps.length) {
          firebase.initializeApp(firebaseConfig);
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
      const toast = document.createElement("div");
      toast.className = `toast ${type}`;
      toast.innerHTML = `
        <i class="fa-solid fa-circle-check" style="color: #10b981;"></i>
        <span>${message}</span>
      `;
      box.appendChild(toast);
      setTimeout(() => {
        toast.style.transition = "all 0.3s ease";
        toast.style.opacity = "0";
        toast.style.transform = "translateY(10px)";
        setTimeout(() => toast.remove(), 300);
      }, 3500);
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
      const btnInv = document.getElementById('header-btn-invoice');
      const viewCust = document.getElementById('view-customer-ledger');
      const viewCash = document.getElementById('view-cash-register');
      const viewExp = document.getElementById('view-expense-tracker');
      const viewPartner = document.getElementById('view-partner-fund');
      const viewInv = document.getElementById('view-invoice-generator');

      btnCust.classList.toggle('active', tab === 'customer');
      btnCash.classList.toggle('active', tab === 'cashbook');
      if (btnExp) btnExp.classList.toggle('active', tab === 'expense');
      if (btnPartner) btnPartner.classList.toggle('active', tab === 'partner');
      if (btnInv) btnInv.classList.toggle('active', tab === 'invoice');

      viewCust.style.display = (tab === 'customer') ? 'block' : 'none';
      viewCash.style.display = (tab === 'cashbook') ? 'block' : 'none';
      if (viewExp) viewExp.style.display = (tab === 'expense') ? 'block' : 'none';
      if (viewPartner) viewPartner.style.display = (tab === 'partner') ? 'block' : 'none';
      if (viewInv) viewInv.style.display = (tab === 'invoice') ? 'block' : 'none';

      if (tab === 'customer') {
        refreshUI();
      } else if (tab === 'cashbook') {
        updateCashbookUI();
      } else if (tab === 'expense') {
        updateExpenseUI();
      } else if (tab === 'partner') {
        updatePartnerUI();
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

    // Cashbook Realtime Sync Setup
    function initCashbookRealtime() {
      // 1. Load local cache first
      allCashRecords = loadCashFromLocalStorage() || [];
      updateCashbookUI();

      // 2. Firebase Cloud Realtime Listener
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
        });
      }
    }

    function updateCashbookUI() {
      let cashIn = 0;
      let bkashIn = 0;
      let rocketIn = 0;
      let otherIn = 0;
      let cashbookOutTotal = 0;
      let todayIn = 0;

      const todayStr = formatLocalDateISO(new Date());

      allCashRecords.forEach(r => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'in';
        const acc = (r.account || 'Cash').toLowerCase();

        // Expenses / Outflows only deduct from Total Funds, never from Cash/bKash balances
        if (type === 'out') {
          cashbookOutTotal += amt;
          return;
        }

        if (r.date === todayStr) {
          todayIn += amt;
        }

        if (acc.includes('cash')) {
          cashIn += amt;
        } else if (acc.includes('bkash')) {
          bkashIn += amt;
        } else if (acc.includes('rocket')) {
          rocketIn += amt;
        } else {
          otherIn += amt;
        }
      });

      // Include all Business Expenses logged in Expense Tracker (দৈনিক খরচ খাতা)
      let expenseTrackerTotal = 0;
      if (Array.isArray(allExpenseRecords)) {
        allExpenseRecords.forEach(e => {
          expenseTrackerTotal += parseFloat(e.amount || 0);
        });
      }

      const grossInflow = cashIn + bkashIn + rocketIn + otherIn;
      const combinedExpenses = cashbookOutTotal + expenseTrackerTotal;
      const grandFund = grossInflow - combinedExpenses;

      // Update Cashbook KPIs (Cash, bKash, Rocket keep full balance untouched by expenses)
      const elCashNet = document.getElementById('cash-net-total');
      if (elCashNet) elCashNet.textContent = formatBDT(cashIn);
      const elCashIn = document.getElementById('cash-in-total');
      if (elCashIn) elCashIn.textContent = formatBDT(cashIn);

      const elBkashNet = document.getElementById('bkash-net-total');
      if (elBkashNet) elBkashNet.textContent = formatBDT(bkashIn);
      const elBkashIn = document.getElementById('bkash-in-total');
      if (elBkashIn) elBkashIn.textContent = formatBDT(bkashIn);

      const elRocketNet = document.getElementById('rocket-net-total');
      if (elRocketNet) elRocketNet.textContent = formatBDT(rocketIn);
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

      // Update Nav Badges
      const elNavCust = document.getElementById('nav-badge-customer-count');
      if (elNavCust) elNavCust.textContent = `${allRecords.length} জন`;
      const elNavCash = document.getElementById('nav-badge-cash-net');
      if (elNavCash) elNavCash.textContent = `ক্যাশ: ৳ ${formatBDT(cashIn)}`;
      const elNavBkash = document.getElementById('nav-badge-bkash-net');
      if (elNavBkash) elNavBkash.textContent = `বিকাশ: ৳ ${formatBDT(bkashIn)}`;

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

      let inCount = 0, outCount = 0, cashCount = 0, bkashCount = 0;
      allCashRecords.forEach(r => {
        const type = r.type || 'in';
        const acc = (r.account || 'Cash').toLowerCase();
        if (type === 'in') inCount++; else outCount++;
        if (acc.includes('cash')) cashCount++;
        if (acc.includes('bkash')) bkashCount++;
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

      let filtered = allCashRecords.filter(r => {
        const type = r.type || 'in';
        const acc = r.account || 'Cash';

        if (currentCashFilter === 'in' && type !== 'in') return false;
        if (currentCashFilter === 'out' && type !== 'out') return false;
        if (currentCashFilter === 'Cash' && !acc.toLowerCase().includes('cash')) return false;
        if (currentCashFilter === 'bKash' && !acc.toLowerCase().includes('bkash')) return false;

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
        } else if (accLower.includes('rocket')) {
          accBadge = `<span class="account-badge rocket"><i class="fa-solid fa-bolt"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('bank')) {
          accBadge = `<span class="account-badge bank"><i class="fa-solid fa-building-columns"></i> ${escapeHtml(acc)}</span>`;
        } else if (accLower.includes('total') || accLower.includes('fund')) {
          accBadge = `<span class="account-badge bank" style="background: rgba(212, 175, 55, 0.16); color: var(--gold-primary); border-color: rgba(212, 175, 55, 0.35);"><i class="fa-solid fa-vault"></i> ${escapeHtml(acc)}</span>`;
        }

        let typeBadge = type === 'in' 
          ? `<span class="entry-type-badge type-in"><i class="fa-solid fa-circle-down"></i> জমা</span>` 
          : `<span class="entry-type-badge type-out"><i class="fa-solid fa-circle-up"></i> খরচ</span>`;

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
            ${type === 'in' ? `৳ ${formatBDT(amt)}` : '-'}
          </td>
          <td class="text-right amount-val" style="color: var(--accent-red); font-weight: 700;">
            ${type === 'out' ? `৳ ${formatBDT(amt)}` : '-'}
          </td>
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              <button class="action-btn" onclick="openCashEditModal(${r.id})" title="সম্পাদনা">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteCashRecord(${r.id})" title="মুছে ফেলুন">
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
        <span>ক্যাশ / বিকাশ হিসাব এন্ট্রি</span>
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
        saveBtn.innerHTML = '<i class="fa-solid fa-arrow-up-from-bracket"></i> <span>খরচ এন্ট্রি সেভ করুন</span>';
        amtInput.style.color = 'var(--accent-red)';
      } else {
        saveBtn.className = 'btn btn-success';
        saveBtn.style.borderColor = '';
        saveBtn.style.color = '#ffffff';
        saveBtn.innerHTML = '<i class="fa-solid fa-floppy-disk"></i> <span>জমা এন্ট্রি সেভ করুন</span>';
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
        <span>ক্যাশ / বিকাশ হিসাব সম্পাদনা</span>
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

      const typeLabel = data.type === 'in' ? 'জমা' : 'খরচ';
      showToast(`✅ ৳${formatBDT(data.amount)} (${data.account}) ${typeLabel} হিসাব সফলভাবে সেভ হয়েছে!`);
      return true;
    }

    async function deleteCashRecord(id) {
      const targetId = Number(id);
      const rec = allCashRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      const desc = rec.source ? `"${rec.source}"` : `${rec.account}-এর`;
      if (!confirm(`আপনি কি নিশ্চিত যে ${desc} ৳${formatBDT(rec.amount)} হিসাবটি মুছে ফেলতে চান?`)) {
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
      showToast('🗑️ হিসাবটি মুছে ফেলা হয়েছে');
    }

    function exportCashbookCSV() {
      if (allCashRecords.length === 0) {
        alert('এক্সপোর্ট করার মতো কোনো ক্যাশ বা বিকাশ লেনদেন পাওয়া যায়নি।');
        return;
      }

      let csv = '﻿SL,Date,Account,Type,Source / Details,Reference / TrxID,Inflow (BDT),Outflow (BDT),Notes\r\n';

      allCashRecords.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'in';
        const inAmt = type === 'in' ? amt : 0;
        const outAmt = type === 'out' ? amt : 0;
        csv += `${idx + 1},"${r.date || ''}","${r.account || ''}","${type === 'in' ? 'Inflow (জমা)' : 'Outflow (খরচ)'}","${(r.source || '').replace(/"/g, '""')}","${(r.ref || '').replace(/"/g, '""')}",${inAmt},${outAmt},"${(r.notes || '').replace(/"/g, '""')}"\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_Cash_bKash_Register_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 ক্যাশ ও বিকাশ খাতা Excel (CSV) ডাউনলোড সম্পন্ন হয়েছে');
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

        const cat = r.category || '📝 অন্যান্য খরচ';
        catMap[cat] = (catMap[cat] || 0) + amt;
      });

      // Find top category
      let topCat = 'নেই';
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
      if (elNavExp) elNavExp.textContent = `খরচ: ৳ ${formatBDT(totalExp)}`;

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
      if (!cat) return '<span class="cat-badge other">📝 অন্যান্য</span>';
      if (cat.includes('প্যাকেজিং')) return `<span class="cat-badge pkg">${escapeHtml(cat)}</span>`;
      if (cat.includes('ডেলিভারি')) return `<span class="cat-badge deliv">${escapeHtml(cat)}</span>`;
      if (cat.includes('মাল') || cat.includes('কাপড়')) return `<span class="cat-badge stock">${escapeHtml(cat)}</span>`;
      if (cat.includes('বুস্টিং')) return `<span class="cat-badge ads">${escapeHtml(cat)}</span>`;
      if (cat.includes('ভাড়া')) return `<span class="cat-badge rent">${escapeHtml(cat)}</span>`;
      if (cat.includes('বিদ্যুৎ') || cat.includes('ইন্টারনেট')) return `<span class="cat-badge util">${escapeHtml(cat)}</span>`;
      if (cat.includes('বেতন')) return `<span class="cat-badge staff">${escapeHtml(cat)}</span>`;
      if (cat.includes('নাস্তা')) return `<span class="cat-badge tea">${escapeHtml(cat)}</span>`;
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
              <button class="action-btn" onclick="openExpenseEditModal(${r.id})" title="সম্পাদনা">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteExpenseRecord(${r.id})" title="মুছে ফেলুন">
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
        <span>দৈনিক খরচ হিসাব এন্ট্রি (Add Expense)</span>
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
      document.getElementById('exp-form-category').value = rec.category || '📝 অন্যান্য খরচ';
      document.getElementById('exp-form-amount').value = rec.amount || 0;
      document.getElementById('exp-form-date').value = rec.date || new Date().toISOString().split('T')[0];
      document.getElementById('exp-form-account').value = rec.account || 'Cash';
      document.getElementById('exp-form-voucher').value = rec.voucher || '';
      document.getElementById('exp-form-desc').value = rec.description || '';
      document.getElementById('exp-form-notes').value = rec.notes || '';

      document.getElementById('expense-modal-title').innerHTML = `
        <i class="fa-solid fa-pen-to-square" style="color: #f87171;"></i>
        <span>খরচ হিসাব সম্পাদনা (Edit Expense)</span>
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

      showToast(`✅ ৳${formatBDT(data.amount)} খরচের হিসাব (${data.category}) সফলভাবে সেভ হয়েছে!`);
      return true;
    }

    async function deleteExpenseRecord(id) {
      const targetId = Number(id);
      const rec = allExpenseRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      const desc = rec.description ? `"${rec.description}"` : `${rec.category}-এর`;
      if (!confirm(`আপনি কি নিশ্চিত যে ${desc} ৳${formatBDT(rec.amount)} খরচের হিসাবটি মুছে ফেলতে চান?`)) {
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
      showToast('🗑️ খরচের হিসাবটি মুছে ফেলা হয়েছে');
    }

    function exportExpenseCSV() {
      if (allExpenseRecords.length === 0) {
        alert('এক্সপোর্ট করার মতো কোনো খরচের হিসাব পাওয়া যায়নি।');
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
      showToast('📥 খরচ খাতা Excel (CSV) ডাউনলোড সম্পন্ন হয়েছে');
    }


    // ==========================================================================
    // ==========================================================================
    // PARTNER FUND (৪ পার্টনারের শুক্রবারের জমা ও খরচ তহবিল) STATE & METHODS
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
      showToast('✅ পার্টনারদের WhatsApp নাম্বার সফলভাবে সংরক্ষিত হয়েছে!');
    }

    function updatePartnerPhonesUI() {
      ['Ifty', 'Ratul', 'Hasib', 'Tanjir'].forEach(name => {
        const phone = partnerPhoneNumbers[name] || '';
        const key = name.toLowerCase();
        const valElem = document.getElementById(`partner-phone-val-${key}`);
        if (valElem) {
          valElem.textContent = phone ? phone : '+ নাম্বার দিন';
          valElem.style.color = phone ? 'var(--accent-wa)' : 'var(--text-dim)';
        }
      });
    }

    function toBengaliNumerals(str) {
      const bnDigits = ['০', '১', '২', '৩', '৪', '৫', '৬', '৭', '৮', '৯'];
      return String(str).replace(/[0-9]/g, w => bnDigits[parseInt(w, 10)]);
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

    function formatFridayBengali(dateStr) {
      if (!dateStr) return '';
      try {
        const parts = dateStr.split('-');
        if (parts.length === 3) {
          const year = toBengaliNumerals(parts[0]);
          const monthIdx = parseInt(parts[1], 10) - 1;
          const day = toBengaliNumerals(String(parseInt(parts[2], 10)).padStart(2, '0'));
          const monthsBn = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"];
          return `${day} ${monthsBn[monthIdx] || parts[1]} ${year} (শুক্রবার)`;
        }
      } catch (e) {}
      return dateStr + ' (শুক্রবার)';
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
        if (offset === 0) tag = ' [চলতি সপ্তাহ ⭐]';
        else if (offset === -1) tag = ' [গত সপ্তাহ]';
        else if (offset === 1) tag = ' [পরবর্তী সপ্তাহ]';

        fridayList.push({
          dateStr: iso,
          label: `${formatFridayBengali(iso)}${tag}`,
          isCurrent: (offset === 0)
        });
      }

      // If an existing record has an older Friday date not in list, prepend it
      if (selectedVal && !fridayList.some(f => f.dateStr === selectedVal)) {
        fridayList.unshift({
          dateStr: selectedVal,
          label: formatFridayBengali(selectedVal),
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
      if (elFriDate) elFriDate.textContent = formatFridayBengali(activeFri);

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
            pillElem.innerHTML = `<i class="fa-solid fa-circle-check"></i> <span>চলতি শুক্রবার: ২৫০৳ জমা সম্পন্ন</span>`;
          } else {
            pillElem.className = 'partner-friday-status-pill due';
            pillElem.innerHTML = `<i class="fa-solid fa-clock"></i> <span>চলতি শুক্রবার: ২৫০৳ বাকি</span>`;
          }
        }

        if (btnWa) {
          if (isPaid) {
            btnWa.style.opacity = '0.65';
            btnWa.title = 'ইতোমধ্যে এই শুক্রবারের ২৫০৳ জমা দিয়েছেন';
          } else {
            btnWa.style.opacity = '1';
            btnWa.title = 'বৃহস্পতিবার WhatsApp রিমাইন্ডার পাঠান';
          }
        }
      });

      // Update Nav Badge
      const elNavPart = document.getElementById('nav-badge-partner-balance');
      if (elNavPart) elNavPart.textContent = `ফান্ড: ৳ ${formatBDT(netBalance)}`;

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

      if (nLower.includes('ifty') || nLower.includes('ইফতি')) {
        return `<span class="partner-badge ifty"><i class="fa-solid fa-user-tie"></i> Ifty (ইফতি)</span>`;
      } else if (nLower.includes('ratul') || nLower.includes('রাতুল')) {
        return `<span class="partner-badge ratul"><i class="fa-solid fa-user-astronaut"></i> Ratul (রাতুল)</span>`;
      } else if (nLower.includes('hasib') || nLower.includes('হাসিব')) {
        return `<span class="partner-badge hasib"><i class="fa-solid fa-user-ninja"></i> Hasib (হাসিব)</span>`;
      } else if (nLower.includes('tanjir') || nLower.includes('তানজির')) {
        return `<span class="partner-badge tanjir"><i class="fa-solid fa-user-gear"></i> Tanjir (তানজির)</span>`;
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
          ? `<span class="entry-type-badge type-in"><i class="fa-solid fa-circle-down"></i> জমা</span>`
          : `<span class="entry-type-badge type-out"><i class="fa-solid fa-circle-up"></i> খরচ</span>`;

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
              <button class="action-btn" onclick="openPartnerEditModal(${r.id})" title="সম্পাদনা">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deletePartnerRecord(${r.id})" title="মুছে ফেলুন">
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
        document.getElementById('partner-form-desc').value = 'শুক্রবার ২৫০ টাকা জমা';
        document.getElementById('partner-form-name').value = 'Ifty';
        populateFridayOptions();
      }

      updatePartnerModalTheme();
      document.getElementById('partner-fund-modal').classList.add('active');
    }

    function openQuickPartnerDeposit(partnerName) {
      openPartnerModal('deposit');
      document.getElementById('partner-form-name').value = partnerName;
      document.getElementById('partner-form-desc').value = `${partnerName}-এর শুক্রবার ২৫০ টাকা জমা`;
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
        dateLabel.innerHTML = 'খরচের তারিখ (Expense Date) <span class="req">*</span>';
        if (fridaySelect) fridaySelect.style.display = 'none';
        if (standardDate) {
          standardDate.style.display = 'block';
          if (!standardDate.value) standardDate.value = new Date().toISOString().split('T')[0];
        }
        saveBtn.className = 'btn btn-outline';
        saveBtn.style.borderColor = 'rgba(239, 68, 68, 0.6)';
        saveBtn.style.color = 'var(--accent-red)';
        saveBtn.innerHTML = '<i class="fa-solid fa-arrow-up-from-bracket"></i> <span>ফান্ড খরচ সেভ করুন</span>';
        amtInput.style.color = 'var(--accent-red)';
      } else {
        dateLabel.innerHTML = 'শুক্রবার জমার তারিখ (Friday Date) <span class="req">*</span>';
        if (fridaySelect) {
          fridaySelect.style.display = 'block';
          if (!fridaySelect.value) populateFridayOptions();
        }
        if (standardDate) standardDate.style.display = 'none';
        saveBtn.className = 'btn btn-success';
        saveBtn.style.borderColor = '';
        saveBtn.style.color = '#ffffff';
        saveBtn.innerHTML = '<i class="fa-solid fa-floppy-disk"></i> <span>জমা হিসাব সেভ করুন</span>';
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

      const typeLabel = (data.type === 'deposit') ? 'জমা' : 'খরচ';
      showToast(`✅ ${data.partner}-এর ৳${formatBDT(data.amount)} (${data.method}) ${typeLabel} সফলভাবে সেভ হয়েছে!`);
      return true;
    }

    async function deletePartnerRecord(id) {
      const targetId = Number(id);
      const rec = allPartnerRecords.find(r => Number(r.id) === targetId);
      if (!rec) return;

      if (!confirm(`আপনি কি নিশ্চিত যে ${rec.partner}-এর ৳${formatBDT(rec.amount)} হিসাবটি মুছে ফেলতে চান?`)) {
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
      showToast('🗑️ পার্টনার হিসাবটি মুছে ফেলা হয়েছে');
    }

    // WhatsApp Reminder Send Functions
    function sendPartnerWhatsAppReminder(partnerName) {
      let rawPhone = partnerPhoneNumbers[partnerName] || '';
      let phone = rawPhone.replace(/[^0-9]/g, '');

      if (!phone) {
        showToast(`⚠️ ${partnerName}-এর WhatsApp নাম্বার দেওয়া নেই! দয়া করে নাম্বার দিন।`);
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
      const friDisplay = formatFridayBengali(activeFri);

      const msg = 
`আসসালামু আলাইকুম ${partnerName} ভাই! 🤝
আগামীকাল ${friDisplay}, আমাদের অফসাইড এক্সপোর্টস পার্টনার তহবিলের সাপ্তাহিক ২৫০ টাকা জমা দেওয়ার দিন।

💳 জমা দেওয়ার মাধ্যম:
• bKash: 01834093932 (Personal)
• Rocket: 018927170930
• অথবা নগদ ক্যাশ (Cash)

টাকা পাঠিয়ে লেজার খাতায় বা মেসেঞ্জার/হোয়াটসঅ্যাপ গ্রুপে কনফার্ম করার অনুরোধ রইল। ধন্যবাদ! 🤝
- অফসাইড এক্সপোর্টস (Offside Exports)`;

      const waUrl = `https://wa.me/${phone}?text=${encodeURIComponent(msg)}`;
      window.open(waUrl, '_blank');
      showToast(`💬 ${partnerName}-এর WhatsApp রিমাইন্ডার উইন্ডো খোলা হয়েছে!`);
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
        showToast('🎉 মাশাল্লাহ! চলতি শুক্রবারের জন্য ৪ জন পার্টনারই ২৫০৳ জমা দিয়েছেন!');
        return;
      }

      const namesBn = duePartners.map(n => {
        if (n === 'Ifty') return 'ইফতি';
        if (n === 'Ratul') return 'রাতুল';
        if (n === 'Hasib') return 'হাসিব';
        if (n === 'Tanjir') return 'তানজির';
        return n;
      }).join(', ');

      const proceed = confirm(`চলতি শুক্রবারের ২৫০৳ তহবিল জমা এখনো বাকি আছে: ${namesBn}\n\nআপনি কি তাদের WhatsApp রিমাইন্ডার পাঠাতে চান?`);
      if (!proceed) return;

      duePartners.forEach((pName, idx) => {
        setTimeout(() => {
          sendPartnerWhatsAppReminder(pName);
        }, idx * 800);
      });
    }

    function exportPartnerFundCSV() {
      if (allPartnerRecords.length === 0) {
        alert('এক্সপোর্ট করার মতো কোনো পার্টনার লেনদেন পাওয়া যায়নি।');
        return;
      }

      let csv = '﻿SL,Date,Partner,Type,Payment Method,Description,Deposit (BDT),Expense (BDT)\r\n';

      allPartnerRecords.forEach((r, idx) => {
        const amt = parseFloat(r.amount || 0);
        const type = r.type || 'deposit';
        const inAmt = (type === 'deposit') ? amt : 0;
        const outAmt = (type === 'expense') ? amt : 0;
        csv += `${idx + 1},"${r.date || ''}","${r.partner || ''}","${type === 'deposit' ? 'Deposit (জমা)' : 'Expense (খরচ)'}","${r.method || ''}","${(r.description || '').replace(/"/g, '""')}",${inAmt},${outAmt}\r\n`;
      });

      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Offside_4_Partners_Fund_${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('📥 পার্টনার খাতা Excel (CSV) ডাউনলোড সম্পন্ন হয়েছে');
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
            console.warn("Firebase realtime error, falling back:", err);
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
        text.innerHTML = '<strong style="color: var(--accent-green);"><i class="fa-solid fa-cloud"></i> Cloud Live Connected</strong> (সকল ডিভাইসে লাইভ সিঙ্ক চালু)';
      } else if (state === "mysql") {
        pill.style.borderColor = "rgba(16, 185, 129, 0.5)";
        pill.style.background = "rgba(16, 185, 129, 0.15)";
        text.innerHTML = '<strong style="color: var(--accent-green);"><i class="fa-solid fa-database"></i> MySQL Connected</strong> (XAMPP ডাটাবেজে সংরক্ষিত)';
      } else if (state === "checking") {
        pill.style.borderColor = "rgba(245, 158, 11, 0.4)";
        pill.style.background = "rgba(245, 158, 11, 0.1)";
        text.innerHTML = '<strong style="color: var(--accent-amber);"><i class="fa-solid fa-spinner fa-spin"></i> Connecting Cloud...</strong>';
      } else {
        pill.style.borderColor = "rgba(56, 189, 248, 0.4)";
        pill.style.background = "rgba(56, 189, 248, 0.1)";
        text.innerHTML = '<strong style="color: var(--accent-cyan);"><i class="fa-solid fa-hard-drive"></i> Browser Storage Active</strong> (ব্রাউজারে পার্মানেন্ট সেভ)';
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
          showToast(isEdit ? "✅ হিসাব সফলভাবে আপডেট হয়েছে!" : "✅ নতুন কাস্টমার ক্লাউডে সেভ হয়েছে (সবার ফোনে লাইভ)!");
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
        showToast(isEdit ? "✅ হিসাব সফলভাবে আপডেট হয়েছে!" : "✅ নতুন কাস্টমার স্থায়ীভাবে সেভ হয়েছে!");
      }
      return true;
    }

    async function deleteRecord(id) {
      const targetId = Number(id);
      const rec = allRecords.find(r => Number(r.id) === targetId);
      const name = rec ? rec.client_name : "এই কাস্টমারের";
      if (!confirm(`আপনি কি নিশ্চিত যে "${name}"-এর হিসাবটি মুছে ফেলতে চান?`)) {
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
      showToast("🗑️ হিসাবটি ক্লাউড থেকে স্থায়ীভাবে মুছে ফেলা হয়েছে");
    }

    async function addIncrementalPayment(id, amount, method, notes) {
      const targetId = Number(id);
      const rec = allRecords.find(r => Number(r.id) === targetId);
      if (!rec) return false;

      const newReceived = parseFloat(rec.amount_received || 0) + parseFloat(amount || 0);
      const newDue = parseFloat(rec.total_bill || 0) - newReceived;
      rec.amount_received = newReceived;
      rec.receivable_due = newDue;
      rec.payment_method = method || rec.payment_method;
      rec.status = computeStatus(rec.total_bill, newReceived);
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
      showToast(`✅ ৳${amount} টাকা জমা যোগ হয়েছে (সবার ফোনে লাইভ আপডেট)!`);
      return true;
    }

    async function clearAllRecords() {
      if (confirm("⚠️ আপনি কি নিশ্চিত যে ক্লাউড ডাটাবেজের সকল কাস্টমারের হিসাব স্থায়ীভাবে মুছে ফেলতে চান?")) {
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
        showToast("🗑️ সকল হিসাব সফলভাবে মুছে ফেলা হয়েছে");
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
      if (elNavCust) elNavCust.textContent = `${allRecords.length} জন`;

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
          statusBadge = '<span class="badge-status paid"><i class="fa-solid fa-circle-check"></i> পরিশোধ</span>';
        } else if (status === 'partial') {
          statusBadge = '<span class="badge-status partial"><i class="fa-solid fa-circle-half-stroke"></i> আংশিক</span>';
        } else {
          statusBadge = '<span class="badge-status due"><i class="fa-solid fa-circle-xmark"></i> বাকি</span>';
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
          <td class="text-right amount-val">৳ ${formatBDT(bill)}</td>
          <td class="text-right amount-val" style="color: var(--accent-green);">${rcvd > 0 ? `৳ ${formatBDT(rcvd)}` : '-'}</td>
          <td class="text-right">
            <span class="amount-due-highlight ${due <= 0 ? 'cleared' : ''}">
              ${due <= 0 ? '৳ 0 (পরিশোধ)' : `৳ ${formatBDT(due)}`}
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
              <button class="action-btn pay" onclick="openQuickPayModal(${r.id})" title="টাকা জমা নিন">
                <i class="fa-solid fa-plus"></i>
              </button>
              <button class="action-btn" onclick="openReceiptModal(${r.id})" title="মানি রসিদ দেখুন ও প্রিন্ট করুন">
                <i class="fa-solid fa-receipt"></i>
              </button>
              <button class="action-btn wa" onclick="sendWhatsAppReminder(${r.id})" title="কাস্টমারকে WhatsApp এ হিসাব পাঠান">
                <i class="fa-brands fa-whatsapp"></i>
              </button>
              <button class="action-btn" onclick="openEditModal(${r.id})" title="সম্পাদনা / এডিট করুন">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn del" onclick="deleteRecord(${r.id})" title="ডিলিট করুন">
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
        <span>নতুন কাস্টমারের হিসাব যোগ করুন</span>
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
        <span>কাস্টমার হিসাব সম্পাদনা (Edit Record)</span>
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

      const recordObj = {
        date,
        client_name: clientName,
        invoice_no: invoiceNo,
        total_bill: totalBill,
        amount_received: amountReceived,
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
        alert('টাকার পরিমাণ অবশ্যই ০-এর বেশি হতে হবে');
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
      document.getElementById('rcpt-due').textContent = due <= 0 ? '৳ 0 (পরিশোধ)' : `৳ ${formatBDT(due)}`;
      document.getElementById('rcpt-method').textContent = rec.payment_method || 'Cash / bKash';
      document.getElementById('rcpt-notes').textContent = rec.notes || 'কোনো নোট নেই';

      document.getElementById('receipt-modal').classList.add('active');
    }

    function closeReceiptModal() {
      document.getElementById('receipt-modal').classList.remove('active');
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
            body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; padding: 30px; }
            .receipt-container { max-width: 450px; margin: 0 auto; border: 1px solid #ddd; padding: 24px; border-radius: 8px; }
            .receipt-header { text-align: center; border-bottom: 2px dashed #999; padding-bottom: 14px; margin-bottom: 14px; }
            .receipt-header h2 { margin: 0; font-size: 24px; }
            .receipt-table { width: 100%; border-collapse: collapse; margin: 15px 0; }
            .receipt-table td { padding: 8px 0; border-bottom: 1px solid #eee; }
            .receipt-total-row { font-weight: bold; border-top: 2px solid #000; }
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

      const message = `আসসালামু আলাইকুম ${rec.client_name} ভাই/ম্যাম,
Offside Exports থেকে বলছি। আপনার অর্ডারের হিসাব বিবরণী:

• মোট বিল: ৳ ${formatBDT(bill)}
• জমা দেওয়া হয়েছে: ৳ ${formatBDT(rcvd)}
• অবশিষ্ট বাকি (Due): ৳ ${formatBDT(due)}

বাকি টাকা পরিশোধের জন্য আমাদের নিম্নোক্ত একাউন্টে পাঠাতে পারেন:
📱 bKash: 01834093932
🚀 Rocket: 018927170930

পেমেন্ট করার পর অনুগ্রহ করে Last 4 Digits অথবা TrxID জানাবেন।
ধন্যবাদ!
— Offside Exports (ESTD 2026)`;

      const encodedMsg = encodeURIComponent(message);
      const phoneDigits = (rec.phone || '').replace(/[^0-9]/g, '');
      const waUrl = phoneDigits ? `https://wa.me/88${phoneDigits}?text=${encodedMsg}` : `https://wa.me/?text=${encodedMsg}`;
      window.open(waUrl, '_blank');
    }

    // Number copy helper
    function copyPaymentNumber(number, name) {
      navigator.clipboard.writeText(number).then(() => {
        showToast(`📋 ${name} নাম্বার: ${number} কপি করা হয়েছে!`);
      }).catch(() => {
        prompt(`কপি করতে চাপুন:`, number);
      });
    }

    // Export to Excel / CSV
    function exportToExcelCSV() {
      if (isServerApiAvailable) {
        window.open(`${XAMPP_API}?action=export_csv`, '_blank');
        return;
      }
      if (allRecords.length === 0) {
        alert('ডাউনলোড করার মতো কোনো রেকর্ড নেই');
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
      showToast('📥 Excel (CSV) ফাইল ডাউনলোড সম্পন্ন হয়েছে');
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
      showToast('💾 ডাটাবেজ ব্যাকআপ (JSON) ডাউনলোড হয়েছে');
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
            if (confirm(`আপনি কি ব্যাকআপ ফাইল থেকে ${recordsToRestore.length} টি রেকর্ড ডাটাবেজে ফিরিয়ে আনতে চান?`)) {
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
                    showToast('✅ ডাটাবেজে ব্যাকআপ সফলভাবে রিস্টোর হয়েছে!');
                    return;
                  }
                } catch (err) {
                  console.warn('API restore failed, applying locally', err);
                }
              }

              persistRecords(recordsToRestore);
              closeBackupModal();
              showToast('✅ ব্যাকআপ ডাটা সফলভাবে ফিরিয়ে আনা হয়েছে!');
            }
          } else {
            alert('সঠিক ব্যাকআপ ফাইল নয় বা কোনো রেকর্ড পাওয়া যায়নি।');
          }
        } catch (err) {
          alert('ফাইল রিড করতে ব্যর্থ হয়েছে: ' + err.message);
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

    let currentInvState = {
      id: null,
      invoiceNumber: 'OE-2026-1001',
      date: formatLocalDateISO(new Date()),
      customerName: 'Rahim Ahmed',
      customerPhone: '01892717093',
      customerAddress: 'House 12, Road 5, Dhanmondi, Dhaka',
      deliveryZone: 'Inside Dhaka',
      deliveryFee: 60,
      discount: 0,
      items: [
        { name: 'Oversized Heavyweight T-Shirt', size: 'L', qty: 2, unitPrice: 750, total: 1500 }
      ],
      subtotal: 1500,
      totalAmount: 1560,
      paidAmount: 1000,
      dueAmount: 560,
      paymentMethod: 'Cash on Delivery (COD)',
      paymentStatus: 'Partially Paid',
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
          if (currentMainTab === 'invoice') {
            invRenderSavedTable();
          }
        }, (err) => {
          console.warn('Firebase invoices sync error:', err);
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

      document.getElementById('inv-number-input').value = currentInvState.invoiceNumber || 'OE-2026-1001';
      document.getElementById('inv-date-input').value = currentInvState.date;
      document.getElementById('inv-cust-name').value = currentInvState.customerName || '';
      document.getElementById('inv-cust-phone').value = currentInvState.customerPhone || '';
      document.getElementById('inv-cust-address').value = currentInvState.customerAddress || '';
      document.getElementById('inv-fee-delivery').value = currentInvState.deliveryFee !== undefined ? currentInvState.deliveryFee : 60;
      document.getElementById('inv-fee-discount').value = currentInvState.discount || 0;
      document.getElementById('inv-fee-paid').value = currentInvState.paidAmount || 0;

      // Sync Delivery Zone select cleanly
      const zoneSel = document.getElementById('inv-delivery-zone');
      if (zoneSel) {
        const feeStr = String(currentInvState.deliveryFee !== undefined ? currentInvState.deliveryFee : 60);
        const matchOpt = Array.from(zoneSel.options).find(o => o.value === feeStr && (currentInvState.deliveryZone || '').toLowerCase().includes(o.text.split('(')[0].trim().toLowerCase()));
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
    }

    function invRegenerateNumber() {
      const rand = Math.floor(1000 + Math.random() * 9000);
      const newNum = 'OE-' + new Date().getFullYear() + '-' + rand;
      currentInvState.id = null;
      currentInvState.invoiceNumber = newNum;
      document.getElementById('inv-number-input').value = newNum;
      invUpdatePreview();
      showToast('🆕 নতুন ইনভয়েস নাম্বার তৈরি হয়েছে: ' + newNum);
    }

    function invHandleFieldChange() {
      currentInvState.customerName = document.getElementById('inv-cust-name').value;
      currentInvState.customerPhone = document.getElementById('inv-cust-phone').value;
      currentInvState.customerAddress = document.getElementById('inv-cust-address').value;
      currentInvState.invoiceNumber = document.getElementById('inv-number-input').value || 'OE-0000';
      currentInvState.date = document.getElementById('inv-date-input').value || formatLocalDateISO(new Date());
      invUpdatePreview();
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
            <input type="text" class="form-control" style="padding: 8px 10px;" value="${escapeHtml(item.name)}" placeholder="পোশাকের নাম..." oninput="invUpdateItemField(${idx}, 'name', this.value)">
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
            <button type="button" class="inv-btn-trash" onclick="invRemoveProductRow(${idx})" title="আইটেম মুছুন">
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
      showToast(`✅ ${name} ইনভয়েসে যোগ হয়েছে!`);
    }

    function invRemoveProductRow(index) {
      if (currentInvState.items.length <= 1) {
        showToast('⚠️ কমপক্ষে ১টি পণ্য থাকতে হবে!');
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

    async function invSaveCurrent(showNotice = true) {
      const name = (currentInvState.customerName || '').trim();
      if (!name) {
        showToast('⚠️ সেভ করার আগে কাস্টমারের নাম লিখুন!');
        document.getElementById('inv-cust-name')?.focus();
        return false;
      }

      if (!currentInvState.id) {
        // Check if invoiceNumber already exists; otherwise create fresh numeric ID
        const existing = allSavedInvoices.find(i => i.invoiceNumber === currentInvState.invoiceNumber);
        currentInvState.id = existing ? existing.id : Date.now();
        currentInvState.createdAt = existing ? (existing.createdAt || Date.now()) : Date.now();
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

      if (showNotice) {
        showToast(`✅ ইনভয়েস #${invoiceObj.invoiceNumber} ক্লাউড ডাটাবেজে সফলভাবে সেভ হয়েছে!`);
      }
      return true;
    }

    function invResetForm(confirmPrompt = true) {
      if (confirmPrompt && !confirm('আপনি কি বর্তমান ফর্ম খালি করে নতুন একটি ইনভয়েস তৈরি করতে চান?')) {
        return;
      }

      const nextNum = 'OE-' + new Date().getFullYear() + '-' + Math.floor(1000 + Math.random() * 9000);
      currentInvState = {
        id: null,
        invoiceNumber: nextNum,
        date: formatLocalDateISO(new Date()),
        customerName: '',
        customerPhone: '',
        customerAddress: '',
        deliveryZone: 'Inside Dhaka',
        deliveryFee: 60,
        discount: 0,
        items: [
          { name: 'Oversized Heavyweight Tee', size: 'L', qty: 1, unitPrice: 750, total: 750 }
        ],
        subtotal: 750,
        totalAmount: 810,
        paidAmount: 0,
        dueAmount: 810,
        paymentMethod: 'Cash on Delivery (COD)',
        paymentStatus: 'Unpaid',
        createdAt: Date.now()
      };

      invInitForm(true);
      showToast('🆕 নতুন ইনভয়েসের জন্য ফর্ম প্রস্তুত!');
    }

    function invLoadIntoEditor(id) {
      const found = allSavedInvoices.find(i => Number(i.id) === Number(id));
      if (!found) return;
      currentInvState = JSON.parse(JSON.stringify(found));
      invInitForm(true);
      invSwitchSubTab('builder');
      showToast(`✏️ ইনভয়েস #${found.invoiceNumber} এডিটর ও প্রিভিউতে লোড হয়েছে!`);
    }

    async function invDeleteSaved(id) {
      const targetId = Number(id);
      const found = allSavedInvoices.find(i => Number(i.id) === targetId);
      if (!found) return;

      if (!confirm(`আপনি কি নিশ্চিত যে ইনভয়েস #${found.invoiceNumber} (${found.customerName})-কে ডাটাবেজ থেকে মুছে ফেলতে চান?`)) {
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
      showToast(`🗑️ ইনভয়েস #${found.invoiceNumber} মুছে ফেলা হয়েছে`);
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
      showToast('📄 হাই-কোয়ালিটি PDF তৈরি হচ্ছে... একটু অপেক্ষা করুন');

      if (!window.html2pdf) {
        showToast('ℹ️ প্রিন্ট উইন্ডো খুলছে (Save as PDF নির্বাচন করুন)');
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
        showToast('✅ ইনভয়েস PDF ডাউনলোড সম্পন্ন হয়েছে!');
      }).catch(err => {
        console.error(err);
        wrap.remove();
        invPrintDoc();
      });
    }

    function invDownloadPNG() {
      const safeName = (currentInvState.invoiceNumber || 'OE-INVOICE').replace(/[^a-zA-Z0-9_-]/g, '-');
      showToast('🖼️ হাই-রেজোলিউশন PNG ছবি তৈরি হচ্ছে...');

      if (!window.html2canvas) {
        showToast('⚠️ ইন্টারনেট সংযোগ না থাকায় প্রিন্ট উইন্ডো ব্যবহার করুন');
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
        showToast('✅ ইনভয়েস PNG ছবি ডাউনলোড হয়েছে! এখন কাস্টমারকে পাঠাতে পারেন।');
      }).catch(err => {
        console.error(err);
        wrap.remove();
        showToast('⚠️ ছবি তৈরি করতে সমস্যা হয়েছে, প্রিন্ট অপশন ব্যবহার করুন।');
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

      const msg =
`আসসালামু আলাইকুম ${custName} ভাই/আপি! 🤝
OFFSIDE EXPORTS থেকে আপনার অর্ডার ইনভয়েস বিবরণী:

🧾 Invoice No: ${currentInvState.invoiceNumber}
📅 Date: ${currentInvState.date}
📍 Address: ${currentInvState.customerAddress || '-'}

👕 অর্ডারকৃত পণ্যসমূহ:
${itemsLines}

🚚 Delivery Charge: ৳${formatBDT(currentInvState.deliveryFee)}
${currentInvState.discount > 0 ? `🎁 Discount: -৳${formatBDT(currentInvState.discount)}\n` : ''}💰 Total Amount: ৳${formatBDT(currentInvState.totalAmount)}
✅ Paid Amount: ৳${formatBDT(currentInvState.paidAmount)}
📌 Due Amount: ৳${formatBDT(currentInvState.dueAmount)} (${currentInvState.paymentStatus})

💳 পেমেন্ট মাধ্যম:
• bKash: 01834093932
• Rocket: 018927170930

আমাদের সাথে কেনাকাটার জন্য ধন্যবাদ! ❤️
— OFFSIDE EXPORTS (ESTD 2026)`;

      let url = `https://wa.me/?text=${encodeURIComponent(msg)}`;
      if (rawPhone) {
        if (rawPhone.startsWith('0')) rawPhone = '88' + rawPhone;
        else if (!rawPhone.startsWith('880')) rawPhone = '880' + rawPhone;
        url = `https://wa.me/${rawPhone}?text=${encodeURIComponent(msg)}`;
      }
      window.open(url, '_blank');
      showToast(`💬 কাস্টমারের জন্য WhatsApp ইনভয়েস মেসেজ খোলা হয়েছে!`);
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
          <td class="text-center">
            <div class="row-actions" style="justify-content: center;">
              <button class="action-btn" onclick="invLoadIntoEditor(${inv.id})" title="খুলুন, এডিট ও ডাউনলোড করুন">
                <i class="fa-solid fa-pen-to-square"></i>
              </button>
              <button class="action-btn wa" onclick="invLoadIntoEditor(${inv.id}); setTimeout(invShareWhatsApp, 150);" title="কাস্টমারকে WhatsApp দিন">
                <i class="fa-brands fa-whatsapp"></i>
              </button>
              <button class="action-btn del" onclick="invDeleteSaved(${inv.id})" title="মুছে ফেলুন">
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
        alert('এক্সপোর্ট করার মতো কোনো সেভ করা ইনভয়েস পাওয়া যায়নি।');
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
      showToast('💾 সব সেভ করা ইনভয়েস JSON ব্যাকআপ ডাউনলোড হয়েছে');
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
          btn.title = 'ডার্ক মোডে ফিরে যান (Switch to Dark Mode)';
        } else {
          icon.className = 'fa-solid fa-sun';
          btn.title = 'হোয়াইট / লাইট মোড চালু করুন (Switch to White Mode)';
        }
      }

      try {
        localStorage.setItem(THEME_STORAGE_KEY, normalized);
      } catch (e) {}

      if (showFeedback && typeof showToast === 'function') {
        showToast(normalized === 'light'
          ? '☀️ হোয়াইট (Light) মোড চালু হয়েছে!'
          : '🌙 ডার্ক (Dark) মোড চালু হয়েছে!');
      }
    }

    function toggleTheme() {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      applyTheme(current === 'light' ? 'dark' : 'light', true);
    }

    // Initialize application on window load
    window.addEventListener('DOMContentLoaded', () => {
      const savedTheme = (() => {
        try { return localStorage.getItem(THEME_STORAGE_KEY); } catch (e) { return 'dark'; }
      })();
      applyTheme(savedTheme || 'dark', false);
      initStorageEngine();
      initCashbookRealtime();
      initExpenseRealtime();
      initPartnerRealtime();
      initInvoiceRealtime();
    });
  </script>
</body>
</html>
'''

# Replace placeholders
final_html = HTML_CONTENT.replace('__LOGO_DATA__', logo_base64)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Successfully generated index.html. Total size: {os.path.getsize('index.html')} bytes.")
