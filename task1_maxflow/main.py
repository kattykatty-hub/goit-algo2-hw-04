"""main.py: run max-flow on logistics network."""
import pandas as pd
from graph import build_logistics_graph
from edmonds_karp import edmonds_karp
from collections import defaultdict
import os

OUTPUT_DIR = os.path.dirname(__file__)

def aggregate_terminal_to_shop(flows, terminals, warehouses, shops):
    t_to_w = {(t, w): flows.get(t, {}).get(w, 0) for t in terminals for w in warehouses}
    w_to_s = {(w, s): flows.get(w, {}).get(s, 0) for w in warehouses for s in shops}

    w_total_out = {w: sum(w_to_s[(w, s)] for s in shops) for w in warehouses}

    t_to_s = defaultdict(float)

    for t in terminals:
        for w in warehouses:
            f_tw = t_to_w[(t, w)]
            if f_tw == 0:
                continue
            tot = w_total_out[w]
            if tot == 0:
                continue
            for s in shops:
                f_ws = w_to_s[(w, s)]
                if f_ws == 0:
                    continue
                portion = f_tw * (f_ws / tot)
                t_to_s[(t, s)] += portion

    # clean rounding
    for k in list(t_to_s.keys()):
        v = round(t_to_s[k], 6)
        if abs(v - round(v)) < 1e-6:
            v = int(round(v))
        t_to_s[k] = v

    rows = []
    for (t, s), v in sorted(t_to_s.items()):
        if v != 0:
            rows.append({"Термінал": t, "Магазин": s, "Фактичний Потік (одиниць)": v})

    return pd.DataFrame(rows)

def write_report(max_flow, df_t_s, terminals, shops, out_path):
    term_summary = df_t_s.groupby("Термінал")["Фактичний Потік (одиниць)"].sum().reset_index()
    shop_summary = df_t_s.groupby("Магазин")["Фактичний Потік (одиниць)"].sum().reset_index()

    lines = []
    lines.append("# Звіт: Аналіз максимального потоку\n")
    lines.append(f"**Максимальний потік:** {max_flow}\n")
    lines.append("## Підсумок по терміналах:\n")
    lines.append(term_summary.to_markdown(index=False))
    lines.append("\n## Підсумок по магазинах:\n")
    lines.append(shop_summary.to_markdown(index=False))

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def main():
    graph, nodes, source, sink, terminals, warehouses, shops = build_logistics_graph()
    max_flow, flows = edmonds_karp(graph, source, sink)

    df = aggregate_terminal_to_shop(flows, terminals, warehouses, shops)
    csv_path = os.path.join(OUTPUT_DIR, "terminal_to_shop_flows.csv")
    df.to_csv(csv_path, index=False)

    report_path = os.path.join(OUTPUT_DIR, "report.md")
    write_report(max_flow, df, terminals, shops, report_path)

    print("Max flow =", max_flow)
    print("CSV saved:", csv_path)
    print("Report saved:", report_path)

if __name__ == "__main__":
    main()
