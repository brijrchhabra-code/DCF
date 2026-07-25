import assumptions as assump
import initStat as initial

def forecastRevenue(time):
    return (initial.revenue*(1 + assump.revenueGrowth) ** time)

def FCF(rev, prevRev):
    NOPAT = (rev * assump.ebitMargins) *(1 - assump.taxRate)
    DA = assump.deprecation * rev
    return NOPAT + DA - (rev * assump.capEx) - ((rev - prevRev) * assump.workingCap)

def totalCalculator(freeCash, time):
    return freeCash/((1 + assump.discountRate)**time)


def adjustedTotalProfit():
    total = 0 
    for i in range(1, assump.forcastLength+1):
        revenue = forecastRevenue(i)
        freeCash = FCF(revenue, forecastRevenue(i-1))
        total += totalCalculator(freeCash, i)

    return total

print(adjustedTotalProfit())

