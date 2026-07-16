import json
from collections import Counter

def main():
    print("===================================================", flush=True)
    print("        COMPOSIO DATA ANALYSIS & CLUSTERING        ", flush=True)
    print("===================================================", flush=True)
    
    # Load raw results
    with open("raw_results.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        
    total_apps = len(data)
    print(f"[Analysis] Loaded {total_apps} apps for clustering.", flush=True)
    
    # Initialize aggregators
    categories = {}
    auth_counts = Counter()
    access_counts = Counter()
    verdict_counts = Counter()
    blocker_counts = Counter()
    
    category_access = {} # category -> {self_serve: X, gated: Y}
    category_verdict = {} # category -> {yes: X, no: Y}
    
    easy_wins = []
    outreach_needed = []
    
    for app_name, app_data in data.items():
        cat = app_data["category"]
        verdict = app_data["verdict"]
        access = app_data["access_type"]
        blocker = app_data["blocker"]
        
        # Categories
        categories[cat] = categories.get(cat, 0) + 1
        
        # Auth methods
        for auth in app_data["auth_methods"]:
            auth_counts[auth.lower()] += 1
            
        # Access type
        access_counts[access] += 1
        
        # Verdict
        verdict_counts[verdict] += 1
        
        # Blockers
        if verdict == "no":
            # Simplify/normalize blockers
            norm_blocker = "Paid Tier Required"
            if "sales" in blocker.lower() or "partner" in blocker.lower() or "outreach" in blocker.lower() or "contact" in blocker.lower() or "contract" in blocker.lower():
                norm_blocker = "Partner/Sales Gate"
            elif "waitlist" in blocker.lower() or "private beta" in blocker.lower() or "invite" in blocker.lower():
                norm_blocker = "Private Beta / Waitlist"
            elif "no standalone" in blocker.lower() or "no api" in blocker.lower() or "missing" in blocker.lower():
                norm_blocker = "No Public Standalone API"
            blocker_counts[norm_blocker] += 1
            
        # Category breakdown
        if cat not in category_access:
            category_access[cat] = {"self-serve": 0, "gated": 0}
        category_access[cat][access] += 1
        
        if cat not in category_verdict:
            category_verdict[cat] = {"yes": 0, "no": 0}
        category_verdict[cat][verdict] += 1
        
        # Easy Wins vs Outreach
        if verdict == "yes" and access == "self-serve":
            easy_wins.append(app_name)
        elif access == "gated":
            outreach_needed.append(app_name)
            
    # Normalize auth methods to percentages
    auth_stats = {}
    for auth, count in auth_counts.items():
        auth_stats[auth] = {
            "count": count,
            "percentage": round((count / total_apps) * 100, 1)
        }
        
    access_stats = {}
    for acc, count in access_counts.items():
        access_stats[acc] = {
            "count": count,
            "percentage": round((count / total_apps) * 100, 1)
        }
        
    verdict_stats = {}
    for verd, count in verdict_counts.items():
        verdict_stats[verd] = {
            "count": count,
            "percentage": round((count / total_apps) * 100, 1)
        }
        
    blocker_stats = {}
    total_blocked = verdict_counts.get("no", 0)
    for block, count in blocker_counts.items():
        blocker_stats[block] = {
            "count": count,
            "percentage_of_blocked": round((count / total_blocked) * 100, 1) if total_blocked > 0 else 0
        }
        
    summary = {
        "metadata": {
            "total_apps": total_apps,
            "total_categories": len(categories)
        },
        "overall_stats": {
            "auth_distribution": auth_stats,
            "access_type_distribution": access_stats,
            "verdict_distribution": verdict_stats,
            "blockers_distribution": blocker_stats
        },
        "category_breakdown": {
            "counts": categories,
            "access": category_access,
            "verdict": category_verdict
        },
        "segmentation": {
            "easy_wins": {
                "count": len(easy_wins),
                "apps": sorted(easy_wins)
            },
            "outreach_needed": {
                "count": len(outreach_needed),
                "apps": sorted(outreach_needed)
            }
        }
    }
    
    # Save analysis summary
    with open("analysis_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
        
    print(f"[Analysis Success] Total Easy Wins: {len(easy_wins)} apps", flush=True)
    print(f"[Analysis Success] Total Gated/Outreach: {len(outreach_needed)} apps", flush=True)
    print(f"[Analysis Success] Summary saved to: analysis_summary.json", flush=True)
    print("===================================================", flush=True)

if __name__ == "__main__":
    main()
