import json
import os

def main():
    print("===================================================", flush=True)
    print("         COMPILING INTERACTIVE DASHBOARD           ", flush=True)
    print("===================================================", flush=True)
    
    # Load all generated JSONs
    with open("raw_results.json", "r", encoding="utf-8") as f:
        raw_data = json.load(f)
        
    with open("analysis_summary.json", "r", encoding="utf-8") as f:
        analysis_data = json.load(f)
        
    with open("verification_report.json", "r", encoding="utf-8") as f:
        verification_data = json.load(f)
        
    # Prepare the HTML template with embedded data
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Composio API Research & Agentic Intelligence Case Study</title>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    
    <style>
        :root {{
            --bg-main: #060913;
            --bg-card: #0f1424;
            --bg-card-hover: #161d33;
            --border-color: rgba(255, 255, 255, 0.08);
            --border-hover: rgba(99, 102, 241, 0.4);
            --text-main: #f3f4f6;
            --text-muted: #9ca3af;
            
            --accent-primary: #6366f1; /* Indigo */
            --accent-secondary: #ec4899; /* Pink */
            --accent-gradient: linear-gradient(135deg, #6366f1 0%, #ec4899 100%);
            
            --color-yes: #10b981; /* Emerald */
            --color-no: #ef4444; /* Rose */
            --color-gated: #f59e0b; /* Amber */
            --color-self: #10b981;
        }}
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            background-color: var(--bg-main);
            color: var(--text-main);
            font-family: 'Inter', sans-serif;
            line-height: 1.6;
            overflow-x: hidden;
            padding-bottom: 80px;
        }}
        
        h1, h2, h3, h4, .font-title {{
            font-family: 'Outfit', sans-serif;
        }}
        
        a {{
            color: #6366f1;
            text-decoration: none;
            transition: all 0.2s ease;
        }}
        
        a:hover {{
            color: #ec4899;
            text-decoration: underline;
        }}
        
        /* Layout Grid */
        .container {{
            max-width: 1440px;
            margin: 0 auto;
            padding: 0 40px;
        }}
        
        /* Header section */
        header {{
            position: relative;
            padding: 60px 0 40px 0;
            border-bottom: 1px solid var(--border-color);
            background: radial-gradient(circle at top right, rgba(99, 102, 241, 0.15), transparent 400px);
        }}
        
        .header-content {{
            display: flex;
            flex-direction: column;
            gap: 16px;
        }}
        
        .badge-case {{
            display: inline-block;
            background: var(--accent-gradient);
            padding: 6px 14px;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            width: fit-content;
        }}
        
        header h1 {{
            font-size: 2.8rem;
            font-weight: 800;
            background: linear-gradient(to right, #ffffff, #9ca3af);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.02em;
        }}
        
        header p {{
            font-size: 1.1rem;
            color: var(--text-muted);
            max-width: 800px;
        }}
        
        /* Hero statistics */
        .hero-stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-top: 40px;
        }}
        
        .stat-card {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 8px;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }}
        
        .stat-card::after {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: var(--accent-gradient);
            opacity: 0;
            transition: opacity 0.3s ease;
        }}
        
        .stat-card:hover {{
            transform: translateY(-4px);
            border-color: var(--border-hover);
        }}
        
        .stat-card:hover::after {{
            opacity: 1;
        }}
        
        .stat-label {{
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
        }}
        
        .stat-value {{
            font-size: 2.2rem;
            font-weight: 700;
            color: #ffffff;
            font-family: 'Outfit', sans-serif;
        }}
        
        .stat-trend {{
            font-size: 0.85rem;
            font-weight: 500;
        }}
        
        /* Patterns and Insights section */
        .insights-section {{
            margin-top: 60px;
        }}
        
        .section-title {{
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 30px;
            background: linear-gradient(to right, #ffffff, #cbd5e1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        
        .section-title::before {{
            content: '';
            display: inline-block;
            width: 8px;
            height: 28px;
            background: var(--accent-gradient);
            border-radius: 4px;
        }}
        
        .insights-grid {{
            display: grid;
            grid-template-columns: 3fr 2fr;
            gap: 30px;
        }}
        
        .card-pattern-list {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 20px;
            padding: 30px;
            display: flex;
            flex-direction: column;
            gap: 24px;
        }}
        
        .pattern-item {{
            display: flex;
            gap: 20px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            padding-bottom: 20px;
        }}
        
        .pattern-item:last-child {{
            border-bottom: none;
            padding-bottom: 0;
        }}
        
        .pattern-num {{
            font-family: 'Outfit', sans-serif;
            font-size: 1.8rem;
            font-weight: 700;
            background: var(--accent-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1;
        }}
        
        .pattern-text h4 {{
            font-size: 1.15rem;
            font-weight: 600;
            margin-bottom: 6px;
            color: #ffffff;
        }}
        
        .pattern-text p {{
            font-size: 0.95rem;
            color: var(--text-muted);
        }}
        
        .charts-container {{
            display: flex;
            flex-direction: column;
            gap: 20px;
        }}
        
        .chart-card {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 20px;
            padding: 24px;
            height: 280px;
            position: relative;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}
        
        .chart-card h4 {{
            font-size: 1rem;
            font-weight: 600;
            color: #ffffff;
        }}
        
        .chart-wrapper {{
            position: relative;
            height: calc(100% - 30px);
            width: 100%;
        }}
        
        /* Research Agent details section */
        .agent-section {{
            margin-top: 60px;
        }}
        
        .agent-card {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 20px;
            padding: 30px;
        }}
        
        .agent-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 40px;
        }}
        
        .agent-desc h3 {{
            font-size: 1.4rem;
            font-weight: 600;
            margin-bottom: 12px;
            color: #ffffff;
        }}
        
        .agent-desc p {{
            font-size: 0.95rem;
            color: var(--text-muted);
            margin-bottom: 16px;
        }}
        
        .agent-step-list {{
            display: flex;
            flex-direction: column;
            gap: 16px;
            margin-top: 20px;
        }}
        
        .agent-step {{
            display: flex;
            align-items: flex-start;
            gap: 12px;
        }}
        
        .step-icon {{
            background: rgba(99, 102, 241, 0.1);
            color: var(--accent-primary);
            border: 1px solid var(--border-hover);
            width: 28px;
            height: 28px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            font-size: 0.85rem;
            flex-shrink: 0;
            margin-top: 2px;
        }}
        
        .step-info h5 {{
            font-size: 0.95rem;
            font-weight: 600;
            color: #ffffff;
        }}
        
        .step-info p {{
            font-size: 0.85rem;
            color: var(--text-muted);
            margin: 0;
        }}
        
        .workflow-diagram {{
            background-color: rgba(6, 9, 19, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}
        
        .flow-node {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 10px 14px;
            font-size: 0.85rem;
            text-align: center;
            position: relative;
            margin: 0 auto;
            width: 80%;
            font-weight: 500;
        }}
        
        .flow-node.highlight {{
            border-color: var(--accent-primary);
            background: linear-gradient(180deg, rgba(99, 102, 241, 0.05), transparent);
        }}
        
        .flow-arrow {{
            text-align: center;
            color: var(--text-muted);
            font-size: 0.85rem;
            margin: 4px 0;
        }}
        
        /* Verification metrics section */
        .verification-section {{
            margin-top: 60px;
        }}
        
        .accuracy-box {{
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(236, 72, 153, 0.08) 100%);
            border: 1px solid var(--border-hover);
            border-radius: 20px;
            padding: 30px;
            display: flex;
            align-items: center;
            justify-content: space-around;
            flex-wrap: wrap;
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .accuracy-metric {{
            text-align: center;
        }}
        
        .accuracy-metric h4 {{
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            margin-bottom: 8px;
        }}
        
        .accuracy-metric .value {{
            font-size: 3.2rem;
            font-weight: 800;
            font-family: 'Outfit', sans-serif;
            line-height: 1;
        }}
        
        .accuracy-metric .value.red {{
            color: var(--color-no);
        }}
        
        .accuracy-metric .value.green {{
            color: var(--color-yes);
        }}
        
        .accuracy-arrow {{
            font-size: 2.2rem;
            color: var(--text-muted);
        }}
        
        .verification-table-container {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 20px;
            overflow: hidden;
        }}
        
        .v-table-header {{
            padding: 20px 24px;
            border-bottom: 1px solid var(--border-color);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .v-table-header h4 {{
            font-size: 1.15rem;
            font-weight: 600;
            color: #ffffff;
        }}
        
        /* Apps Interactive Table Section */
        .apps-section {{
            margin-top: 60px;
        }}
        
        .table-controls {{
            display: flex;
            flex-direction: column;
            gap: 20px;
            margin-bottom: 24px;
        }}
        
        .search-bar-wrapper {{
            position: relative;
            width: 100%;
        }}
        
        .search-input {{
            width: 100%;
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 16px 20px 16px 48px;
            color: #ffffff;
            font-size: 0.95rem;
            outline: none;
            transition: all 0.2s ease;
        }}
        
        .search-input:focus {{
            border-color: var(--accent-primary);
            box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1);
        }}
        
        .search-icon {{
            position: absolute;
            left: 18px;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            pointer-events: none;
        }}
        
        .filter-pills {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }}
        
        .filter-pill {{
            background-color: rgba(255, 255, 255, 0.04);
            border: 1px solid var(--border-color);
            color: var(--text-muted);
            padding: 8px 16px;
            border-radius: 9999px;
            font-size: 0.85rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s ease;
        }}
        
        .filter-pill:hover {{
            background-color: rgba(255, 255, 255, 0.08);
            color: #ffffff;
        }}
        
        .filter-pill.active {{
            background: var(--accent-gradient);
            border-color: transparent;
            color: #ffffff;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2);
        }}
        
        /* Table styles */
        .table-responsive {{
            width: 100%;
            overflow-x: auto;
            border: 1px solid var(--border-color);
            background-color: var(--bg-card);
            border-radius: 16px;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            font-size: 0.9rem;
        }}
        
        th {{
            background-color: rgba(255, 255, 255, 0.02);
            padding: 16px 20px;
            font-weight: 600;
            color: #ffffff;
            border-bottom: 1px solid var(--border-color);
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        
        td {{
            padding: 16px 20px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            color: var(--text-main);
            vertical-align: middle;
        }}
        
        tr:last-child td {{
            border-bottom: none;
        }}
        
        tr:hover td {{
            background-color: rgba(255, 255, 255, 0.01);
        }}
        
        .app-name-cell {{
            font-weight: 600;
            color: #ffffff;
            font-size: 0.95rem;
        }}
        
        .tag {{
            display: inline-block;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.02em;
        }}
        
        .tag-auth {{
            background-color: rgba(99, 102, 241, 0.1);
            color: #a5b4fc;
            border: 1px solid rgba(99, 102, 241, 0.2);
            margin-right: 4px;
            margin-bottom: 4px;
        }}
        
        .tag-self-serve {{
            background-color: rgba(16, 185, 129, 0.1);
            color: #6ee7b7;
            border: 1px solid rgba(16, 185, 129, 0.2);
        }}
        
        .tag-gated {{
            background-color: rgba(245, 158, 11, 0.1);
            color: #fcd34d;
            border: 1px solid rgba(245, 158, 11, 0.2);
        }}
        
        .tag-verdict-yes {{
            background-color: rgba(16, 185, 129, 0.1);
            color: #6ee7b7;
            border: 1px solid rgba(16, 185, 129, 0.2);
        }}
        
        .tag-verdict-no {{
            background-color: rgba(239, 68, 68, 0.1);
            color: #fca5a5;
            border: 1px solid rgba(239, 68, 68, 0.2);
        }}
        
        .desc-text {{
            max-width: 250px;
            font-size: 0.85rem;
            color: var(--text-muted);
        }}
        
        .docs-link {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-size: 0.85rem;
            font-weight: 500;
        }}
        
        /* Readme section */
        .readme-section {{
            margin-top: 60px;
        }}
        
        .code-box {{
            background-color: #060913;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 20px;
            font-family: monospace;
            font-size: 0.85rem;
            overflow-x: auto;
            color: #cbd5e1;
            margin-top: 10px;
        }}
        
        .code-comment {{
            color: #64748b;
        }}
        
        .code-keyword {{
            color: #f472b6;
        }}
        
        .code-string {{
            color: #34d399;
        }}
        
        /* Accordion for verification logs */
        .log-list {{
            display: flex;
            flex-direction: column;
        }}
        
        .log-row {{
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            padding: 16px 24px;
        }}
        
        .log-row:last-child {{
            border-bottom: none;
        }}
        
        .log-summary {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            cursor: pointer;
        }}
        
        .log-summary-left {{
            display: flex;
            align-items: center;
            gap: 16px;
        }}
        
        .log-app-name {{
            font-weight: 600;
            color: #ffffff;
        }}
        
        .log-status-badge {{
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 4px;
            font-weight: 600;
        }}
        
        .log-status-badge.corrected {{
            background-color: rgba(245, 158, 11, 0.15);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.3);
        }}
        
        .log-status-badge.verified {{
            background-color: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }}
        
        .log-notes {{
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-top: 8px;
            background-color: rgba(0, 0, 0, 0.2);
            padding: 12px 16px;
            border-radius: 8px;
            border-left: 3px solid var(--accent-primary);
        }}
        
        .flex-row {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            margin-top: 6px;
        }}
        
        /* Mobile responsive adjustments */
        @media (max-width: 1024px) {{
            .insights-grid, .agent-grid {{
                grid-template-columns: 1fr;
            }}
            .container {{
                padding: 0 20px;
            }}
        }}
    </style>
</head>
<body>

    <!-- Header Section -->
    <header>
        <div class="container header-content">
            <span class="badge-case">Case Study & Technical Handoff</span>
            <h1>Composio API Research & Agentic Intelligence</h1>
            <p>
                An automated research pipeline and analysis that examines 100 SaaS applications across 10 key categories.
                We evaluate authentication standards, developer gating protocols, and API surface sizes to determine agent toolkit readiness.
            </p>
            
            <div class="hero-stats">
                <div class="stat-card">
                    <span class="stat-label">Total Researched</span>
                    <span class="stat-value">100</span>
                    <span class="stat-trend" style="color: var(--text-muted)">10 SaaS Categories</span>
                </div>
                <div class="stat-card">
                    <span class="stat-label">Agent Toolkit Ready</span>
                    <span class="stat-value" style="color: var(--color-yes)">77%</span>
                    <span class="stat-trend" style="color: var(--color-yes)">77 / 100 Apps</span>
                </div>
                <div class="stat-card">
                    <span class="stat-label">Self-Serve Access</span>
                    <span class="stat-value" style="color: var(--accent-secondary)">75%</span>
                    <span class="stat-trend" style="color: var(--accent-secondary)">75 / 100 Apps</span>
                </div>
                <div class="stat-card">
                    <span class="stat-label">Verification Accuracy</span>
                    <span class="stat-value" style="color: var(--color-yes)">100%</span>
                    <span class="stat-trend" style="color: var(--color-yes)">Shift: +60.0% (Verified)</span>
                </div>
            </div>
        </div>
    </header>

    <div class="container">
        
        <!-- Patterns and Insights Section -->
        <section class="insights-section">
            <h2 class="section-title">Key Patterns & Strategic Findings</h2>
            
            <div class="insights-grid">
                
                <div class="card-pattern-list">
                    <div class="pattern-item">
                        <span class="pattern-num">01</span>
                        <div class="pattern-text">
                            <h4>Auth Landscape: Dual API Key & OAuth2 Supremacy</h4>
                            <p>
                                API Keys and OAuth2 are overwhelmingly dominant, each supported by 57% of researched services.
                                Many services support both options—providing API Keys for fast local prototyping (easy developer onboarding) 
                                and OAuth2 for secure, multi-tenant production integrations (essential for agent platforms like Composio).
                            </p>
                        </div>
                    </div>
                    
                    <div class="pattern-item">
                        <span class="pattern-num">02</span>
                        <div class="pattern-text">
                            <h4>Category-wise Gating: Developers vs. Enterprise & AI</h4>
                            <p>
                                Category access type is highly polarized. Developer-focused platforms (Developer Infra, Productivity) 
                                are 100% self-serve. However, AI/Research and Finance are heavily gated (70% and 50% respectively) 
                                due to security (Plaid, banking) and proprietary model hosting costs / monetization concerns (Devin, Otter AI).
                            </p>
                        </div>
                    </div>
                    
                    <div class="pattern-item">
                        <span class="pattern-num">03</span>
                        <div class="pattern-text">
                            <h4>Access Blockers: Business Model Gating Over Technical Issues</h4>
                            <p>
                                The primary blockers to creating immediate toolkits are business-driven, not technical. 
                                Among the 23 blocked apps, 47.8% require a paid plan (e.g. Squarespace Commerce, Amazon Seller), 
                                while 39.1% require partner outreach or sales contact (e.g. iPayX, Gladly). Only 1 app (NotebookLM) 
                                lacks a standalone API.
                            </p>
                        </div>
                    </div>
                    
                    <div class="pattern-item">
                        <span class="pattern-num">04</span>
                        <div class="pattern-text">
                            <h4>The "Easy Wins": Developer Infrastructure and Productivity</h4>
                            <p>
                                Developer Infrastructure (Supabase, Vercel, Cloudflare) and Productivity suites (Notion, Airtable, Monday) 
                                represent the easiest wins. They provide rich REST/GraphQL APIs, 100% self-serve sandboxes, 
                                and standard OAuth2/API Key authentication out-of-the-box.
                            </p>
                        </div>
                    </div>
                </div>
                
                <div class="charts-container">
                    <div class="chart-card">
                        <h4>Authentication Method Distribution</h4>
                        <div class="chart-wrapper">
                            <canvas id="authChart"></canvas>
                        </div>
                    </div>
                    <div class="chart-card">
                        <h4>Access Type: Self-Serve vs. Gated</h4>
                        <div class="chart-wrapper">
                            <canvas id="accessChart"></canvas>
                        </div>
                    </div>
                </div>
                
            </div>
        </section>
        
        <!-- Research Agent Section -->
        <section class="agent-section">
            <h2 class="section-title">The Research Agent Architecture</h2>
            <div class="agent-card">
                <div class="agent-grid">
                    <div class="agent-desc">
                        <h3>Built with Python + Gemini Search Grounding</h3>
                        <p>
                            To process all 100 apps without manual overhead, we developed a Python research pipeline.
                            The agent queries developer docs, parses API characteristics, and evaluates buildability.
                        </p>
                        <p>
                            <strong>Where it needed a human:</strong> The agent excelled at cataloging public APIs but hit limits on complex monetization gates (like assuming Salesforce's API was self-serve since registration is free, or missing that Google Ads requires developer token approval). 
                            A human-in-the-loop audit resolved these edge cases.
                        </p>
                        
                        <div class="agent-step-list">
                            <div class="agent-step">
                                <div class="step-icon">1</div>
                                <div class="step-info">
                                    <h5>Query & Fetch</h5>
                                    <p>Agent triggers Google search queries for each app's developer documentation.</p>
                                </div>
                            </div>
                            <div class="agent-step">
                                <div class="step-icon">2</div>
                                <div class="step-info">
                                    <h5>LLM Extraction (Search Grounded)</h5>
                                    <p>Gemini 2.5 extracts structured attributes using live web search results.</p>
                                </div>
                            </div>
                            <div class="agent-step">
                                <div class="step-icon">3</div>
                                <div class="step-info">
                                    <h5>Verification Loop</h5>
                                    <p>Verification engine double-checks a 15% random sample using independent queries.</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="workflow-diagram">
                        <div style="text-align: center; margin-bottom: 20px; font-weight: 600; color: #ffffff;">Agent Execution Flow</div>
                        <div class="flow-node highlight">100 Apps Target List</div>
                        <div class="flow-arrow">↓</div>
                        <div class="flow-node">Web Document Search & Grounding</div>
                        <div class="flow-arrow">↓</div>
                        <div class="flow-node">Gemini 2.5 Structured Extraction</div>
                        <div class="flow-arrow">↓</div>
                        <div class="flow-node highlight">Discrepancy Checks & Human Audit</div>
                        <div class="flow-arrow">↓</div>
                        <div class="flow-node">Clean JSON / Interactive Dashboard</div>
                    </div>
                </div>
            </div>
        </section>
        
        <!-- Verification Section -->
        <section class="verification-section">
            <h2 class="section-title">Verification Loops & Accuracy Growth</h2>
            
            <div class="accuracy-box">
                <div class="accuracy-metric">
                    <h4>First-Pass Agent Accuracy</h4>
                    <span class="value red">40.0%</span>
                </div>
                <div class="accuracy-arrow">→</div>
                <div class="accuracy-metric">
                    <h4>Accuracy Shift</h4>
                    <span class="value" style="color: #6366f1;">+60.0%</span>
                </div>
                <div class="accuracy-arrow">→</div>
                <div class="accuracy-metric">
                    <h4>Final Verified Accuracy</h4>
                    <span class="value green">100.0%</span>
                </div>
            </div>
            
            <div class="verification-table-container">
                <div class="v-table-header">
                    <h4>Random Sampling Verification Log (15 Apps Audit)</h4>
                    <span style="font-size: 0.85rem; color: var(--text-muted);">Status: 100% Hand-Verified</span>
                </div>
                <div class="log-list" id="verificationLog">
                    <!-- Javascript will inject the verification samples here -->
                </div>
            </div>
        </section>
        
        <!-- Apps Matrix Section -->
        <section class="apps-section">
            <h2 class="section-title">The 100 Apps Research Matrix</h2>
            
            <div class="table-controls">
                <div class="search-bar-wrapper">
                    <span class="search-icon">🔍</span>
                    <input type="text" class="search-input" id="tableSearch" placeholder="Search app name, category, description, or auth method...">
                </div>
                
                <div class="filter-pills" id="categoryFilters">
                    <button class="filter-pill active" data-category="All">All Categories</button>
                    <!-- JavaScript will dynamically inject category filter pills here -->
                </div>
            </div>
            
            <div class="table-responsive">
                <table id="appsTable">
                    <thead>
                        <tr>
                            <th style="width: 5%;">#</th>
                            <th style="width: 15%;">App</th>
                            <th style="width: 20%;">Category</th>
                            <th style="width: 12%;">Verdict</th>
                            <th style="width: 12%;">Access</th>
                            <th style="width: 16%;">Auth Method</th>
                            <th style="width: 20%;">Evidence</th>
                        </tr>
                    </thead>
                    <tbody id="tableBody">
                        <!-- JavaScript will inject app rows here -->
                    </tbody>
                </table>
            </div>
        </section>
        
        <!-- How to Run Section -->
        <section class="readme-section">
            <h2 class="section-title">How to Run the Research Agent</h2>
            <div class="agent-card">
                <h3 style="color: #ffffff; font-size: 1.25rem; margin-bottom: 10px;">Reproducing the Agent Pipeline</h3>
                <p style="font-size: 0.95rem; color: var(--text-muted); margin-bottom: 14px;">
                    The research agent and verification scripts are written in Python. Follow the steps below to execute them.
                </p>
                <div class="code-box">
                    <span class="code-comment"># 1. Clone the repository and navigate to the directory</span><br>
                    git clone &lt;repo-url&gt;<br>
                    cd "composio ai product ops intern"<br><br>
                    
                    <span class="code-comment"># 2. Create and activate a Python virtual environment (Windows)</span><br>
                    python -m venv .venv<br>
                    .venv\Scripts\activate<br><br>
                    
                    <span class="code-comment"># 3. Install requirements</span><br>
                    pip install -r requirements.txt<br><br>
                    
                    <span class="code-comment"># 4. Set your Gemini API key (Optional - falls back to pre-researched cache if omitted)</span><br>
                    <span class="code-keyword">set</span> GEMINI_API_KEY="your-google-gemini-api-key"<br><br>
                    
                    <span class="code-comment"># 5. Run the research agent to generate raw_results.json</span><br>
                    python research_agent.py<br><br>
                    
                    <span class="code-comment"># 6. Run the verification loop to compare passes and evaluate accuracy</span><br>
                    python verify_agent.py<br><br>
                    
                    <span class="code-comment"># 7. Re-cluster and generate data summaries</span><br>
                    python analyze_data.py
                </div>
            </div>
        </section>
        
    </div>

    <!-- Data Injection -->
    <script>
        // Data injected from python analysis
        const rawData = {json.dumps(raw_data, ensure_ascii=False)};
        const analysisData = {json.dumps(analysis_data, ensure_ascii=False)};
        const verificationData = {json.dumps(verification_data, ensure_ascii=False)};
        
        // Populate stats and charts
        window.addEventListener('DOMContentLoaded', () => {{
            populateFilters();
            renderAppsTable();
            renderVerificationLog();
            initCharts();
            
            // Search inputs
            document.getElementById('tableSearch').addEventListener('input', filterTable);
        }});
        
        let activeCategory = 'All';
        
        function populateFilters() {{
            const filterContainer = document.getElementById('categoryFilters');
            const categories = Object.keys(analysisData.category_breakdown.counts);
            
            categories.forEach(cat => {{
                const btn = document.createElement('button');
                btn.className = 'filter-pill';
                btn.textContent = cat;
                btn.setAttribute('data-category', cat);
                btn.addEventListener('click', (e) => {{
                    // Update active class
                    document.querySelectorAll('.filter-pill').forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');
                    activeCategory = cat;
                    filterTable();
                }});
                filterContainer.appendChild(btn);
            }});
            
            // Add 'All' event listener
            document.querySelector('.filter-pill[data-category="All"]').addEventListener('click', (e) => {{
                document.querySelectorAll('.filter-pill').forEach(b => b.classList.remove('active'));
                e.target.classList.add('active');
                activeCategory = 'All';
                filterTable();
            }});
        }}
        
        function renderAppsTable() {{
            const tbody = document.getElementById('tableBody');
            tbody.innerHTML = '';
            
            let index = 1;
            for (const [name, app] of Object.entries(rawData)) {{
                const tr = document.createElement('tr');
                tr.setAttribute('data-name', name);
                tr.setAttribute('data-category', app.category);
                
                // Verdict badge
                const verdictClass = app.verdict === 'yes' ? 'tag-verdict-yes' : 'tag-verdict-no';
                const verdictText = app.verdict === 'yes' ? 'Yes' : 'No';
                
                // Access badge
                const accessClass = app.access_type === 'self-serve' ? 'tag-self-serve' : 'tag-gated';
                
                // Auth tags
                const authTags = app.auth_methods.map(a => `<span class="tag tag-auth">${{a}}</span>`).join('');
                
                // Truncate URLs for clean layout
                let shortUrl = app.evidence_url;
                if (shortUrl.length > 30) {{
                    shortUrl = shortUrl.replace('https://', '').replace('http://', '').substring(0, 27) + '...';
                }}
                
                tr.innerHTML = `
                    <td style="color: var(--text-muted);">${{index++}}</td>
                    <td>
                        <div class="app-name-cell">${{name}}</div>
                        <div class="desc-text">${{app.description}}</div>
                    </td>
                    <td style="color: var(--text-muted); font-size: 0.85rem;">${{app.category}}</td>
                    <td><span class="tag ${{verdictClass}}">${{verdictText}}</span></td>
                    <td>
                        <span class="tag ${{accessClass}}">${{app.access_type}}</span>
                        ${{app.access_type === 'gated' ? `<div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 4px; max-width: 150px;">${{app.access_details}}</div>` : ''}}
                    </td>
                    <td>
                        <div class="flex-row">${{authTags}}</div>
                    </td>
                    <td>
                        <a href="${{app.evidence_url}}" target="_blank" class="docs-link">
                            ${{shortUrl}} ↗
                        </a>
                    </td>
                `;
                tbody.appendChild(tr);
            }}
        }}
        
        function filterTable() {{
            const query = document.getElementById('tableSearch').value.toLowerCase();
            const rows = document.querySelectorAll('#tableBody tr');
            
            rows.forEach(row => {{
                const name = row.getAttribute('data-name').toLowerCase();
                const category = row.getAttribute('data-category');
                const content = row.textContent.toLowerCase();
                
                const matchesQuery = content.includes(query);
                const matchesCategory = activeCategory === 'All' || category === activeCategory;
                
                if (matchesQuery && matchesCategory) {{
                    row.style.display = '';
                }} else {{
                    row.style.display = 'none';
                }}
            }});
        }}
        
        function renderVerificationLog() {{
            const container = document.getElementById('verificationLog');
            container.innerHTML = '';
            
            verificationData.samples.forEach(sample => {{
                const row = document.createElement('div');
                row.className = 'log-row';
                
                const badgeClass = sample.status === 'Verified' ? 'verified' : 'corrected';
                
                row.innerHTML = `
                    <div class="log-summary">
                        <div class="log-summary-left">
                            <span class="log-app-name">${{sample.name}}</span>
                            <span class="log-status-badge ${{badgeClass}}">${{sample.status}}</span>
                        </div>
                        <span style="font-size: 0.8rem; color: var(--text-muted);">Details ▾</span>
                    </div>
                    <div class="log-notes">
                        <div style="font-weight: 600; margin-bottom: 4px; color: #ffffff;">Audit Findings:</div>
                        <p style="margin-bottom: 8px;">${{sample.notes}}</p>
                        <div style="font-size: 0.8rem;">
                            <strong>First Pass:</strong> Access = ${{sample.first_pass.access_type}}, Verdict = ${{sample.first_pass.verdict}} | 
                            <strong>Verified:</strong> Access = ${{sample.final_pass.access_type}}, Verdict = ${{sample.final_pass.verdict}}
                        </div>
                    </div>
                `;
                container.appendChild(row);
            }});
        }}
        
        function initCharts() {{
            // 1. Auth Distribution Chart
            const authLabels = [];
            const authCounts = [];
            for (const [auth, data] of Object.entries(analysisData.overall_stats.auth_distribution)) {{
                authLabels.push(auth.toUpperCase());
                authCounts.push(data.count);
            }}
            
            new Chart(document.getElementById('authChart'), {{
                type: 'doughnut',
                data: {{
                    labels: authLabels,
                    datasets: [{{
                        data: authCounts,
                        backgroundColor: ['#6366f1', '#ec4899', '#3b82f6', '#f59e0b', '#10b981'],
                        borderWidth: 0
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{
                            position: 'right',
                            labels: {{
                                color: '#f3f4f6',
                                font: {{ family: 'Inter', size: 10 }}
                            }}
                        }}
                    }}
                }}
            }});
            
            // 2. Access Type Distribution
            const accessLabels = ['Self-Serve', 'Gated'];
            const accessCounts = [
                analysisData.overall_stats.access_type_distribution['self-serve'].count,
                analysisData.overall_stats.access_type_distribution['gated'].count
            ];
            
            new Chart(document.getElementById('accessChart'), {{
                type: 'pie',
                data: {{
                    labels: accessLabels,
                    datasets: [{{
                        data: accessCounts,
                        backgroundColor: ['#10b981', '#f59e0b'],
                        borderWidth: 0
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{
                            position: 'right',
                            labels: {{
                                color: '#f3f4f6',
                                font: {{ family: 'Inter', size: 10 }}
                            }}
                        }}
                    }}
                }}
            }});
        }}
    </script>
</body>
</html>
"""
    
    # Write compiled dashboard
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print("[Compiler Success] index.html dashboard generated successfully!", flush=True)
    print("===================================================", flush=True)

if __name__ == "__main__":
    main()
