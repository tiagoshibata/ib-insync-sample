import ib_insync as IB

ib = IB.IB()
ib.connect(port=7496, readonly=True)

tickers = []

for pos in ib.positions():
    print(pos)
    if isinstance(pos.contract, IB.Stock):
        print("Is stock")
        contract = IB.Stock(pos.contract.symbol, 'SMART', 'USD')
        ib.qualifyContracts(contract)
        tickers.append(ib.reqMktData(contract, '456'))

ib.sleep(5)

print(len(tickers))
for ticker in tickers:
    print(ticker.dividends)
 
contract = IB.Forex('EURUSD')
print(ib.qualifyContracts(contract))
bars = ib.reqHistoricalData(
    contract, endDateTime='', durationStr='30 D',
    barSizeSetting='1 hour', whatToShow='MIDPOINT', useRTH=True)
# convert to pandas dataframe:
df = IB.util.df(bars)
print(df)
