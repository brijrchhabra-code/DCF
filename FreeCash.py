import assumptions as assump
import initStat as initial

def forecastRevenue(time):
    return (initial.revenue*(1 + assump.revenueGrowth) ** time)

def FCF(rev):
    NOPAT = (rev * assump.ebitMargins) *(1 - assump.taxRate)
    DA = assump.deprecation * rev
    return NOPAT + DA - assump.capEx - (rev * assump.workingCap)

def totalCalculator(freeCash, time):
    return freeCash*(1 + assump.discountRate)**time

def adjustedTotalProfit():
    total = 0 
    for i in range(assump.forcastLength):
        revenue = forecastRevenue(i)
        freeCash = FCF(revenue)
        total += totalCalculator(freeCash, i)
    return total


