import assumptions as assump
import initStat as initial
import beta 

def getWACC():
    equityVal = initial.companyRealSharePrice * assump.shares
    debtVal = assump.debt
    costDebt = initial.riskFree + initial.bondSpread #risk free is the bond yield, so add that to corperate bond spread 
    costEquity = initial.riskFree + beta.getBeta(initial.marketSet, initial.companySet) * initial.ERP #We want the risk free plus what the risk is times how much gain we get for risk

    WACC = (equityVal/ (debtVal+equityVal) * costEquity) + ((debtVal / (debtVal + equityVal)) * costDebt * (1-assump.taxRate))
    return WACC

