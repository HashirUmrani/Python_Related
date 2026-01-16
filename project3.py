import pandas as pd # type: ignore
import seaborn as sns # type: ignore
import matplotlib.pyplot as plt # type: ignore
import networkx as nx # type: ignore
from mlxtend.preprocessing import TransactionEncoder # type: ignore
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules # type: ignore

# Sample transactions
transactions = [
    ['milk', 'bread', 'butter'],
    ['bread', 'butter'],
    ['milk', 'bread'],
    ['milk', 'bread', 'butter', 'jam'],
    ['bread', 'butter']
]

# One-hot encode transaction data
te = TransactionEncoder()
te_ary = te.fit_transform(transactions)
df = pd.DataFrame(te_ary, columns=te.columns_)

# Frequent itemsets using Apriori
frequent_itemsets = apriori(df, min_support=0.5, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)

# ---------------------------
# ✅ Visualization 1: Support vs Itemset Size
# ---------------------------
frequent_itemsets['length'] = frequent_itemsets['itemsets'].apply(lambda x: len(x))

plt.figure(figsize=(8, 5))
sns.barplot(x='length', y='support', data=frequent_itemsets, palette='viridis')
plt.title('Support vs Itemset Length')
plt.xlabel('Itemset Length')
plt.ylabel('Support')
plt.tight_layout()
plt.show()

# ---------------------------
# ✅ Visualization 2: Top Frequent Itemsets
# ---------------------------
top_n = 10
frequent_itemsets['itemsets_str'] = frequent_itemsets['itemsets'].apply(lambda x: ', '.join(list(x)))
top_itemsets = frequent_itemsets.nlargest(top_n, 'support')

plt.figure(figsize=(10, 6))
sns.barplot(x='support', y='itemsets_str', data=top_itemsets, palette='coolwarm')
plt.title(f'Top {top_n} Frequent Itemsets')
plt.xlabel('Support')
plt.ylabel('Itemsets')
plt.tight_layout()
plt.show()

# ---------------------------
# ✅ Visualization 3: Association Rules Graph
# ---------------------------
def draw_rules(rules_df):
    G = nx.DiGraph()
    for _, row in rules_df.iterrows():
        for ante in row['antecedents']:
            for cons in row['consequents']:
                G.add_edge(ante, cons, weight=row['lift'])

    plt.figure(figsize=(10, 7))
    pos = nx.spring_layout(G, k=0.8)
    edges = G.edges(data=True)
    weights = [d['weight'] for (u, v, d) in edges]
    nx.draw(G, pos, with_labels=True, node_color='skyblue', edge_color=weights, edge_cmap=plt.cm.cool, width=2, node_size=1500, font_size=12)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={k: f"{v:.2f}" for k, v in labels.items()})
    plt.title("Association Rules Graph (Lift as Weight)")
    plt.axis('off')
    plt.show()

draw_rules(rules)
