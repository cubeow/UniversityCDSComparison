import pandas as pd
import numpy as np
import random
import math
from CDSDataCleaner import barGraphData

class IndividualBar:
    def __init__(self, maxLen, frames, frameStutters):
        self.maxLen = maxLen
        self.frames = frames
        self.currLength = 0
        self.output = self.currLength
        self.frameStutters = frameStutters
        self.frameStutter = 0

    def update(self):
        self.frameStutter += 1
        if self.frameStutter >= self.frameStutters:
            if self.currLength < self.maxLen:
                self.currLength += self.maxLen/self.frames
            if self.currLength > self.maxLen:
                self.currLength = self.maxLen
            self.output = math.sin(2*math.pi*self.currLength/(4*self.maxLen))*self.maxLen
        return round(self.output, 2)

def interpolateData(filename):
    data = barGraphData(filename)
    headers = [i[0] for i in data]

    df = pd.DataFrame(data)
    df = df.set_index(0).T

    IndividualBars = []

    frameAmount = 15
    frameStuttersLargest = len(df.iloc[0].values)
    frameStutters = frameStuttersLargest
    newRowDf = pd.DataFrame()
    for idx, value in enumerate(df.iloc[0].values):
        frameStutters -= 1
        IndividualBars.append(IndividualBar(value, frameAmount, frameStutters))
    
    for i in range(frameStuttersLargest + frameAmount):
        newRowDict = dict(zip(headers, [i.update() for i in IndividualBars]))
        newRowDf = pd.DataFrame([newRowDict])
        df = pd.concat([df, newRowDf], ignore_index=True)

    df.drop([0], inplace=True)

    return df
