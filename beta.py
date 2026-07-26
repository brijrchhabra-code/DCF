import assumptions as assump
import initStat as initial

# Beta is the slope, m, of the regression line with x-axis as market return and y-axis as company return
#assume x and y are same length
def getBeta(x, y):
    xTot = 0
    yTot = 0
    xyTot = 0
    x2Tot = 0
    n = len(x)
    for i in range(n):
        x2Tot += x[i]**2
        xTot += x[i]
        yTot += y[i]
        xyTot += (x[i]*y[i])
    numerator = n*(xyTot) - (xTot*yTot)
    denominator = n*x2Tot - xTot**2
    print("n:", n)
    print("xTot:", xTot)
    print("yTot:", yTot)
    print("xyTot:", xyTot)
    print("x2Tot:", x2Tot)
    print("numerator:", numerator)
    print("denominator:", denominator)

    return numerator / denominator

print(getBeta(initial.marketSet, initial.companySet))
