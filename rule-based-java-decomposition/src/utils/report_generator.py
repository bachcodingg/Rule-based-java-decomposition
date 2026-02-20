#!/usr/bin/env python3
"""
Report Generator Module

Generates analysis reports in HTML and other formats.
"""

import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional

import pandas as pd

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generates analysis reports and visualizations."""
    
    def __init__(self, config: dict):
        self.config = config
        self.results_dir = Path(config["output"]["results_dir"])
        self.reports_dir = Path(config["output"]["reports_dir"])
        self.charts_dir = Path(config["output"]["charts_dir"])
        
        self.reports_dir.mkdir(parents=True, exist_ok=True)
        self.charts_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_html_report(self, results: Dict, metrics: Dict) -> Path:
        """Generate comprehensive HTML report."""
        final_df = results.get("final", pd.DataFrame())
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rule-Based Java Decomposition Analysis Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
        }}
        .summary-box {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .metric-card {{
            background: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .metric-value {{
            font-size: 32px;
            font-weight: bold;
            color: #2980b9;
        }}
        .metric-label {{
            color: #7f8c8d;
            margin-top: 5px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .severity-warning {{
            background-color: #fff3cd;
        }}
        .severity-critical {{
            background-color: #f8d7da;
        }}
        .severity-severe {{
            background-color: #f5c6cb;
        }}
        .footer {{
            margin-top: 40px;
            text-align: center;
            color: #7f8c8d;
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 Rule-Based Java Decomposition Analysis Report</h1>
        <p>Generated: {timestamp}</p>
        
        <h2>📊 Summary</h2>
        <div class="summary-box">
            <div class="metric-card">
                <div class="metric-value">{len(final_df)}</div>
                <div class="metric-label">Classes Flagged</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{len(final_df[final_df.get("decomposition_recommended", False) == True]) if len(final_df) > 0 else 0}</div>
                <div class="metric-label">Decomposition Recommended</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{metrics.get("precision", 0):.2%}</div>
                <div class="metric-label">Precision</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{metrics.get("recall", 0):.2%}</div>
                <div class="metric-label">Recall</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{metrics.get("f1_score", 0):.2%}</div>
                <div class="metric-label">F1 Score</div>
            </div>
        </div>
        
        <h2>🎯 Top Priority Classes for Decomposition</h2>
        {self._generate_results_table(final_df.head(20))}
        
        <h2>📈 Analysis by Repository</h2>
        {self._generate_repo_summary(final_df)}
        
        <h2>📋 Rule Violations Summary</h2>
        {self._generate_rule_summary(final_df)}
        
        <div class="footer">
            <p>Rule-Based Java Decomposition Analysis Tool</p>
            <p>Report generated automatically</p>
        </div>
    </div>
</body>
</html>'''
        
        report_path = self.reports_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        report_path.write_text(html_content)
        
        return report_path
    
    def _generate_results_table(self, df: pd.DataFrame) -> str:
        """Generate HTML table for results."""
        if len(df) == 0:
            return "<p>No classes flagged for decomposition.</p>"
        
        rows = []
        for _, row in df.iterrows():
            rows.append(f'''
            <tr>
                <td>{row.get("priority_rank", "-")}</td>
                <td>{row.get("class_name", "-")}</td>
                <td>{row.get("repository", "-")}</td>
                <td>{row.get("total_score", 0)}</td>
                <td>{row.get("total_violations", 0)}</td>
                <td>{row.get("rules_triggered", "-")[:50]}...</td>
            </tr>''')
        
        return f'''
        <table>
            <thead>
                <tr>
                    <th>Rank</th>
                    <th>Class Name</th>
                    <th>Repository</th>
                    <th>Score</th>
                    <th>Violations</th>
                    <th>Rules Triggered</th>
                </tr>
            </thead>
            <tbody>
                {"".join(rows)}
            </tbody>
        </table>'''
    
    def _generate_repo_summary(self, df: pd.DataFrame) -> str:
        """Generate repository summary."""
        if len(df) == 0:
            return "<p>No data available.</p>"
        
        summary = df.groupby("repository").agg({
            "class_name": "count",
            "total_score": "sum"
        }).reset_index()
        
        rows = []
        for _, row in summary.iterrows():
            rows.append(f'''
            <tr>
                <td>{row["repository"]}</td>
                <td>{row["class_name"]}</td>
                <td>{row["total_score"]}</td>
            </tr>''')
        
        return f'''
        <table>
            <thead>
                <tr>
                    <th>Repository</th>
                    <th>Classes Flagged</th>
                    <th>Total Score</th>
                </tr>
            </thead>
            <tbody>
                {"".join(rows)}
            </tbody>
        </table>'''
    
    def _generate_rule_summary(self, df: pd.DataFrame) -> str:
        """Generate rule violations summary."""
        if len(df) == 0:
            return "<p>No violations found.</p>"
        
        rules = {}
        for _, row in df.iterrows():
            for rule in str(row.get("rules_triggered", "")).split(", "):
                if rule:
                    rules[rule] = rules.get(rule, 0) + 1
        
        rows = []
        for rule, count in sorted(rules.items(), key=lambda x: -x[1]):
            rows.append(f'''
            <tr>
                <td>{rule}</td>
                <td>{count}</td>
            </tr>''')
        
        return f'''
        <table>
            <thead>
                <tr>
                    <th>Rule</th>
                    <th>Violations</th>
                </tr>
            </thead>
            <tbody>
                {"".join(rows)}
            </tbody>
        </table>'''
    
    def generate_charts(self, results: Dict) -> None:
        """Generate visualization charts."""
        try:
            import matplotlib
            matplotlib.use('Agg')
            import matplotlib.pyplot as plt
            
            final_df = results.get("final", pd.DataFrame())
            
            if len(final_df) == 0:
                return
            
            # Violations by repository
            fig, ax = plt.subplots(figsize=(10, 6))
            repo_counts = final_df.groupby("repository").size()
            repo_counts.plot(kind="bar", ax=ax, color="#3498db")
            ax.set_title("Flagged Classes by Repository")
            ax.set_xlabel("Repository")
            ax.set_ylabel("Number of Classes")
            plt.xticks(rotation=45, ha="right")
            plt.tight_layout()
            plt.savefig(self.charts_dir / "violations_by_repo.png", dpi=150)
            plt.close()
            
            # Score distribution
            fig, ax = plt.subplots(figsize=(10, 6))
            final_df["total_score"].hist(bins=20, ax=ax, color="#2ecc71", edgecolor="black")
            ax.set_title("Distribution of Priority Scores")
            ax.set_xlabel("Priority Score")
            ax.set_ylabel("Frequency")
            plt.tight_layout()
            plt.savefig(self.charts_dir / "score_distribution.png", dpi=150)
            plt.close()
            
            logger.info("Generated visualization charts")
            
        except ImportError:
            logger.warning("matplotlib not available. Skipping chart generation.")
    
    def generate_summary(self, results: Dict) -> Path:
        """Generate JSON summary of results."""
        final_df = results.get("final", pd.DataFrame())
        
        summary = {
            "generated_at": datetime.now().isoformat(),
            "total_classes_flagged": len(final_df),
            "classes_by_repository": final_df.groupby("repository").size().to_dict() if len(final_df) > 0 else {},
            "top_10_priority": final_df.head(10)[["class_name", "repository", "total_score"]].to_dict("records") if len(final_df) > 0 else []
        }
        
        summary_path = self.results_dir / "analysis_summary.json"
        with open(summary_path, "w") as f:
            json.dump(summary, f, indent=2)
        
        return summary_path
