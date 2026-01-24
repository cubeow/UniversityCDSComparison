import pandas as pd
import numpy as np

def loadCDSfromFile(filename):
    CDSdf = pd.read_csv(filename, header=None)
    CDSdfRows = CDSdf.shape[0]

    universitySubsetRow = {}
    organizedDf = pd.DataFrame()

    for row in range(CDSdfRows):
        if CDSdf.iloc[row][0] == "Academic" or CDSdf.iloc[row][0] == "Nonacademic":
            continue

        if 'University' in CDSdf.iloc[row][0] or 'College' in CDSdf.iloc[row][0] or 'Institute' in CDSdf.iloc[row][0]:
            if len(universitySubsetRow) != 0:
                organizedDf = pd.concat([organizedDf, pd.DataFrame([universitySubsetRow])], ignore_index=True)
            universitySubsetRow["University"] = CDSdf.iloc[row][0]
            continue
        
        numpyRow = CDSdf.iloc[row].to_numpy()
        idx = np.where(numpyRow == 'x')[0][0]

        universitySubsetRow[numpyRow[0]] = 4 - idx

        if row == CDSdfRows - 1:
            organizedDf = pd.concat([organizedDf, pd.DataFrame([universitySubsetRow])], ignore_index=True)

    return organizedDf
