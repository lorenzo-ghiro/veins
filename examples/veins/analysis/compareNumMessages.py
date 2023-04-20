from glob import glob
import pandas as pd
import code #code.interact(local=dict(globals(), **locals()))
import re
import matplotlib.pyplot as plt
import seaborn as sns


regex = re.compile("demoVNCDScenario.node\[([\d+])\].appl")
def renameModule(s):
	#demoVNCDScenario.node[4].appl
	nc = regex.search(s).groups()[0]
	return int(nc)

csvs = glob("../results/*.csv")

dfs = []
for csv in csvs:
	fname = csv.lstrip("../results/")
	df = pd.read_csv(csv, sep='\t')
	ttl = int(re.search("NoGui_([\d+])", fname).groups()[0])
	avoidDup = True if fname.startswith("Default") else False
	df['node'] = df['node'].apply(lambda x: renameModule(x))
	df['ttl'] = ttl
	df['dup'] = not avoidDup
	dfs.append(df)

df = pd.concat(dfs)

sns.set_style("whitegrid")
sns.catplot(x='node', hue='ttl', y='generatedWSMs', data=df, kind='bar', col='dup')

plt.savefig("comparisonNumMSGS.pdf", format='pdf')