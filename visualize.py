"""
visualize.py – Standalone charts for Library Management AI Lab
Run: python visualize.py
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# ── Data mirroring library.pl ──────────────────────────
members = ['alice', 'bob', 'carol', 'david', 'eve']
member_type = {'alice':'student','bob':'faculty','carol':'student','david':'faculty','eve':'student'}
due_days = {'student': 14, 'faculty': 30}

borrowed = {
    'alice': [('b001', 5),  ('b003', 12)],
    'bob':   [('b002', 3),  ('b005', 20)],
    'carol': [('b007', 8),  ('b009', 15)],
    'david': [('b004', 2)],
    'eve':   [('b006', 30), ('b008', 7)],
}

def get_fine(member, days):
    allowed = due_days[member_type[member]]
    return max(0, (days - allowed) * 2)

# ── Chart 1: Fines per member ──────────────────────────
fig, ax = plt.subplots(figsize=(8, 4))
fine_totals = {}
for m in members:
    total = sum(get_fine(m, d) for _, d in borrowed.get(m, []))
    fine_totals[m] = total

colors = ['#c62828' if v > 0 else '#2e7d32' for v in fine_totals.values()]
bars = ax.bar(fine_totals.keys(), fine_totals.values(), color=colors, edgecolor='white')
for bar, val in zip(bars, fine_totals.values()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'Rs.{val}', ha='center', va='bottom', fontsize=9, fontweight='bold')
ax.set_title('Total Library Fine per Member', fontweight='bold')
ax.set_ylabel('Fine (Rs.)')
ax.set_ylim(0, max(fine_totals.values()) + 10 if fine_totals.values() else 10)
patches = [mpatches.Patch(color='#c62828', label='Has Fine'),
           mpatches.Patch(color='#2e7d32', label='No Fine')]
ax.legend(handles=patches, fontsize=9)
plt.tight_layout()
plt.savefig('static/chart_fines.png', dpi=120)
plt.close()
print("Saved chart_fines.png")

# ── Chart 2: Days borrowed vs due limit ───────────────
fig, ax = plt.subplots(figsize=(9, 4))
x, labels, bar_colors, due_marks = [], [], [], []
idx = 0
for m in members:
    allowed = due_days[member_type[m]]
    for book_id, days in borrowed.get(m, []):
        x.append(idx)
        labels.append(f"{m}\n{book_id}")
        bar_colors.append('#c62828' if days > allowed else '#388e3c')
        due_marks.append(allowed)
        idx += 1

ax.bar(x, [d for _, d in sum([borrowed[m] for m in members if m in borrowed], [])],
       color=bar_colors, edgecolor='white', width=0.6)
ax.step([-0.5] + x + [x[-1]+0.5],
        [due_marks[0]] + due_marks + [due_marks[-1]],
        color='orange', linewidth=1.5, linestyle='--', label='Due limit', where='mid')
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=7)
ax.set_title('Days Borrowed vs Due Limit', fontweight='bold')
ax.set_ylabel('Days')
patches = [mpatches.Patch(color='#c62828', label='Overdue'),
           mpatches.Patch(color='#388e3c', label='On time'),
           mpatches.Patch(color='orange',  label='Due limit')]
ax.legend(handles=patches, fontsize=8)
plt.tight_layout()
plt.savefig('static/chart_overdue.png', dpi=120)
plt.close()
print("Saved chart_overdue.png")

# ── Chart 3: Category hierarchy graph ─────────────────
fig, ax = plt.subplots(figsize=(7, 4))
G = nx.DiGraph()
edges = [
    ('computer_science','stem'), ('mathematics','stem'), ('science','stem'),
    ('stem','academic'), ('arts','non_stem'), ('history','non_stem'),
    ('non_stem','general')
]
G.add_edges_from(edges)
pos = nx.spring_layout(G, seed=7, k=2)
nx.draw_networkx_nodes(G, pos, node_color='#e8f5e9', node_size=2000, ax=ax)
nx.draw_networkx_labels(G, pos, font_size=7.5, font_color='#1b5e20', ax=ax)
nx.draw_networkx_edges(G, pos, edge_color='#388e3c', arrows=True,
                       arrowsize=18, ax=ax, connectionstyle='arc3,rad=0.1')
ax.set_title('Book Category Hierarchy (Recursive)', fontweight='bold')
ax.axis('off')
plt.tight_layout()
plt.savefig('static/chart_categories.png', dpi=120)
plt.close()
print("Saved chart_categories.png")

# ── Chart 4: Books borrowed per member ────────────────
fig, ax = plt.subplots(figsize=(6, 4))
counts = {m: len(borrowed.get(m, [])) for m in members}
ax.bar(counts.keys(), counts.values(), color='#66bb6a', edgecolor='white')
for i, (m, v) in enumerate(counts.items()):
    ax.text(i, v + 0.05, str(v), ha='center', va='bottom', fontsize=10, fontweight='bold')
ax.set_title('Number of Books Borrowed per Member', fontweight='bold')
ax.set_ylabel('Books')
ax.set_ylim(0, max(counts.values()) + 1)
plt.tight_layout()
plt.savefig('static/chart_borrowed.png', dpi=120)
plt.close()
print("Saved chart_borrowed.png")

print("\nAll charts saved to static/")
