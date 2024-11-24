""" Difference in Difference Analysis on Mortality Rate """

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

vitality_all = pd.read_csv("../../US_VitalStatistics2007_2015Filtered.csv")