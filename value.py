import assumptions as assump
import initStat as initial

def forecastRevenue(time):
    if isinstance(assump.revenueGrowth, float):
        return (initial.revenue*(1 + assump.revenueGrowth) ** time)
    else: 
        revenue = initial.revenue
        for i in range(time):
            revenue *= (1 + assump.revenueGrowth[i])
        return revenue

def FCF(rev, prevRev):
    NOPAT = (rev * assump.ebitMargins) *(1 - assump.taxRate)
    DA = assump.deprecation * rev
    return NOPAT + DA - (rev * assump.capEx) - ((rev - prevRev) * assump.workingCap)

def totalCalculator(freeCash, time):
    return freeCash/((1 + assump.discountRate)**time)


def valuation():
    total = 0 
    FCFLast = 0
    for i in range(1, assump.forcastLength+1):
        revenue = forecastRevenue(i)
        freeCash = FCF(revenue, forecastRevenue(i-1))
        total += totalCalculator(freeCash, i)
        FCFLast = freeCash
    TV = FCFLast*(1 + assump.terminalGrowthRate) / (assump.discountRate - assump.terminalGrowthRate)
    deflTV = TV / ((1 + assump.discountRate)**assump.forcastLength)
    total += deflTV
    return total 

def shareValue(enterpriseValue):
    return (enterpriseValue - assump.debt + assump.cash)/assump.shares

print(valuation())
print(valuation()/assump.shares)
print(shareValue(valuation()))
