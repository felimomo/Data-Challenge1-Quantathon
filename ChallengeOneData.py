import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

N_SITE = 64
SITE_ATTR = [
			'redundance', 
			'water_supply_volume',
			'water_supply_feasibility',
			'aridity',
			'population_density',
		]

def compute_site_score(
		redundance,
		water_supply_volume,
		water_supply_feasibility,
		aridity,
		population_density,
	):
	return (
		0.5 * water_supply_volume * water_supply_feasibility
		+ 
		0.8 * aridity * population_density
		+
		0.55 * redundance * population_density
	)

attr_list = [
	[np.random.rand() for _ in SITE_ATTR]
	for _ in range(N_SITE)
]
site_score = [
	compute_site_score(*attr) for attr in attr_list
]

data = pd.DataFrame(
	[
		[*attr, site_score[i]]
		for i, attr in enumerate(attr_list)
	],
	columns = [*SITE_ATTR, 'site_score'],
)

data.to_csv('site_score.csv')
	
data[['site_score']].plot.hist()

print(data[['site_score']].max())

plt.savefig('score_distr.png')












