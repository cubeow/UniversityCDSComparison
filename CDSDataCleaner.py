import pandas as pd
import numpy as np
from CDSReader import loadCDSfromFile

def barGraphData(filename, sort=True):

    # Output format: [[Factor, value], [Factor, value], [Factor, value], ...]

    df = loadCDSfromFile(filename)

    aggList = []

    for column in df.columns:
        if column != "University":
            aggList.append([column, np.average(df[column].values)])

    if sort:
        aggList = sorted(aggList, key=lambda x: x[1])

    aggList = list(reversed(aggList))

    return aggList

# print(barGraphData("CDSCompilation.csv"))