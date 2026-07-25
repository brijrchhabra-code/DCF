import assumptions as assump
import initStat as initial
import value

equityVal = initial.companyRealSharePrice * assump.shares
debtVal = assump.debt
costDebt = initial.riskFree + initial.bondSpread #risk free is the bond yield, so add that to corperate bond spread 
costEquity = initial.riskFree + initial.beta * initial.ERP #We want the risk free plus what the risk is times how much gain we get for risk

WACC = (equityVal/ (debtVal+equityVal) * costEquity) + ((debtVal / (debtVal + equityVal)) * costDebt * (1-assump.taxRate))
print(WACC)

