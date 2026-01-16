import pandas as pd # type: ignore
from mlxtend.preprocessing import TransactionEncoder # type: ignore
from mlxtend.frequent_patterns import apriori, association_rules # type: ignore
from mlxtend.frequent_patterns import fpgrowth # type: ignore

# Sample transactions
transactions = [
    ['milk', 'bread', 'butter'],
    ['bread', 'butter'],
    ['milk', 'bread'],
    ['milk', 'bread', 'butter', 'jam'],
    ['bread', 'butter']
]

# Convert transactions to one-hot encoded DataFrame
te = TransactionEncoder()
te_data = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_data, columns=te.columns_)
print(df)

# Frequent itemsets using Apriori
frequent_itemsets_apriori = apriori(df, min_support=0.5, use_colnames=True)
print("\nFrequent Itemsets using Apriori:\n", frequent_itemsets_apriori)

# Association rules from Apriori
rules_apriori = association_rules(frequent_itemsets_apriori, metric="lift", min_threshold=1.0)
print("\nAssociation Rules using Apriori:\n", rules_apriori[['antecedents', 'consequents', 'support', 'confidence', 'lift']])


# Frequent itemsets using FP-Growth
frequent_itemsets_fp = fpgrowth(df, min_support=0.5, use_colnames=True)
print("\nFrequent Itemsets using FP-Growth:\n", frequent_itemsets_fp)

# Association rules from FP-Growth
rules_fp = association_rules(frequent_itemsets_fp, metric="lift", min_threshold=1.0)
print("\nAssociation Rules using FP-Growth:\n", rules_fp[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

