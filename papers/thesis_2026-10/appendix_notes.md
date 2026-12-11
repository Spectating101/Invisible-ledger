# Appendices

These appendices hold the detail that the main text points to. Nothing here changes a result in Chapter 5.

## Appendix A. Definition of variables

**Table A1. Definition of variables**

This table lists every variable and symbol used in the empirical analyses, with its definition and data source. BPS is Badan Pusat Statistik, Statistics Indonesia; GDP is gross domestic product; SEC is the US Securities and Exchange Commission; ROA is return on assets; CCI is the consumer confidence index. Form 20-F is the annual report that foreign companies listed in the United States file with the SEC. The subscripts i and t mark the platform and the year. Amounts in the text are in US dollars, at the World Bank's average rate for the year (World Bank 2026). Growth is the simple percentage change, g(X), defined in Panel A.

| Variable | Definition | Source |
|---|---|---|
| *Panel A: Platform measures* | | |
| TransValue | Transaction value (V~it~): everything bought through platform i in year t, in the company’s own currency. Companies also call it gross merchandise value (GMV), gross transaction value (GTV), total payments volume or total processing value (TPV). Tables 5.2 and B2 report it in US$ million, converted at the World Bank's average rate for the year. lnTransValue is its natural logarithm, with the amount in US$ million (Table 5.3). | Company annual reports, annual filings (Form 20-F) and investor releases; Appendix B lists each series |
| Revenue | Revenue (R~it~): what the platform recognizes as its own income in its accounts, for the same business and period as TransValue. Table 5.2 reports it in US$ million, converted as for TransValue. | Company annual reports, annual filings (Form 20-F) and investor releases |
| TakeRate | Take rate (m~it~): Revenue divided by TransValue, the share of each sale that the platform keeps, expressed as a fraction. In Tables 5.2 and 5.3 and in the international and pooled columns of Table 5.6 it is set to its 5th percentile below that value and to its 95th percentile above that value, across all 206 platform-years; the Indonesian columns of Table 5.6 and the moves of Table 5.5 use it as reported. | Company reports |
| FeeRate | Fee rate (f~it~): the platform’s revenue before customer incentives, divided by TransValue. | Company reports |
| IncentiveRate | Incentive rate (s~it~): customer incentives divided by TransValue. Customer incentives are the discounts, vouchers and other promotions that a platform pays for, which accounting rules normally deduct from revenue. Blibli’s incentives are a proxy: its gross profit before discount, which Blibli defines as gross profit after adding back discounts and subsidies, less its net revenue. The proxy also contains the direct costs of third-party revenue, so it overstates Blibli’s incentives. | Company reports |
| Wedge | Invisible wedge (W~it~): TransValue minus Revenue, the part of transaction value that lies outside revenue, in currency. lnWedge is its natural logarithm, with the amount in US$ million. | Company reports |
| EcoRatio | Ecosystem ratio (E~it~): Wedge divided by Revenue, equal to one divided by TakeRate, minus one. The author’s own measure. | Company reports |
| Growth | Growth of X from one year to the next as a share of the first year (g(X~t~)): (X~t~ − X~t−1~) divided by X~t−1~. A value of 0.09 means 9 percent. | Company reports; BPS (2025a, 2025b); London Stock Exchange Group (LSEG) data |
| GrowthDivergence | Growth divergence (D~it~): the growth of Revenue minus the growth of TransValue. A value of 0.62 means 62 percentage points. | Company reports |
| *Panel B: National and survey measures* | | |
| SellerCount | Count of online sellers: BPS’s estimate of the number of businesses selling online in year t (N~t~). | BPS-Statistics Indonesia (2025a, 2025b); BPS e-commerce survey files of the 2021, 2023 and 2024 rounds (licensed) |
| OnlineSales | Total online sales value: BPS’s published value of online sales in year t (Y~t~). | BPS-Statistics Indonesia (2025a, 2025b) |
| SalesPerBusiness | Sales per business: OnlineSales divided by SellerCount (Y~t~ / N~t~). | BPS (2025a, 2025b) |
| OnlineSalesGrowth | Growth of OnlineSales from year t − 1 to year t, as a simple percentage change (equation (9)). | BPS (2025a, 2025b) |
| SellerCountGrowth | Growth of SellerCount from year t − 1 to year t, as a simple percentage change; the extensive margin of equation (9). | BPS (2025a, 2025b) |
| SalesPerBusinessGrowth | Growth of SalesPerBusiness from year t − 1 to year t, as a simple percentage change; the intensive margin of equation (9). | BPS (2025a, 2025b) |
| CountLead | SellerCountGrowth less SalesPerBusinessGrowth, in percentage points; positive when the count of sellers grew faster (Table C6). | BPS (2025a, 2025b) |
| First-time entry | A seller that reports beginning to sell online in the year being measured. The entry test uses the share of such sellers among the sellers of 2023. | BPS e-commerce survey file of the 2024 round (licensed) |
| lnSales | The natural logarithm of a province's online sales value in activity year 2020 or 2022, built from each business's sales bracket, weighted (Table 5.7). The main reading puts each bracket at its middle amount; Table C7 gives the low and high amounts and a second reading of 2020 as revenue brackets times the online share. | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| lnSellers | The natural logarithm of the weighted count of online sellers in a province (Table 5.7). | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| lnTradesPerSeller | The natural logarithm of the yearly number of online sales transactions per seller in a province: each business's average number of online sales transactions a month, times twelve, weighted, divided by the weighted count of sellers (Table 5.7). | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| lnRows | The natural logarithm of the number of survey rows in a province, the survey's own reach (Table 5.7). | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| *Panel C: Market variables* | | |
| MarketValue | Market value (MV~it~): the year-end market value of listed platform i. | London Stock Exchange Group (LSEG) data (licensed) |
| MarketValueGrowth | Growth of market value (g(MV~it~)), the simple percentage change from the previous year, as defined for Growth in Panel A. | LSEG data (licensed) |
| TakeRateGrowth | Growth of the take rate (g(m~it~)), the simple percentage change from the previous year, as defined for Growth in Panel A. | Company reports |
| *Panel D: Variables of the regressions* | | |
| EcoRatio (winsorized) | EcoRatio, set to its 5th percentile below that value and to its 95th percentile above that value, across all 206 platform-years (Tables 5.2 and 5.3 and the international and pooled columns of Table 5.6). | Company reports |
| Ratio of medians | The median of the Indonesian platforms' median take-rate changes divided by that of the international sample (Table C1). | Company reports |
| TakeRateShare | The take rate's share of a revenue move: the absolute GrowthDivergence divided by the sum of the absolute growth of TransValue and the absolute GrowthDivergence, for a pair of consecutive years, with growth as the simple percentage change (Appendix B.2). | Company reports |
| RevenueGrowth | Growth of revenue (g(R~it~)) as defined in Panel A, for consecutive years of one platform only, set to the 5th and 95th percentiles across all platforms. | Company reports |
| TransValueGrowth | Growth of transaction value (g(V~it~)) as defined in Panel A, for consecutive years of one platform only, set to the 5th and 95th percentiles across all platforms. | Company reports |
| Assets | The company's total assets in US$ million, converted at the period-average official exchange rate of the reporting currency. lnAssets is its natural logarithm. For the Indonesian platforms, the amount is that of the company group: GoTo for Tokopedia, GoTo on-demand and GoPay; Sea for Shopee; Bukalapak's group; and Blibli's company. | Annual filings with the U.S. Securities and Exchange Commission (SEC) (U.S. Securities and Exchange Commission 2026); published financial statements; World Bank (2026) |
| ROA | Return on assets: total net income (loss) for the year, including the share of non-controlling interests, divided by total assets, at the level of the company group, as for lnAssets. In Tables 5.2 to 5.4 and in Table 5.6 it is set to its 5th percentile below that value and to its 95th percentile above that value, across all 206 platform-years. | Company annual reports and audited financial statements |
| DebtRatio | Total liabilities divided by total assets, at the level of the company group, as for lnAssets. In Tables 5.2 to 5.4 and in Table 5.6 it is winsorized in the same way as ROA. | Company annual reports and audited financial statements |
| TobinQ | Tobin's Q: the year-end market value of the company plus its total liabilities, divided by its total assets, at the level of the company group, as for lnAssets; winsorized in the same way as ROA. It is used rather than the market-to-book ratio because book equity is not positive in several platform-years. | London Stock Exchange Group (2026), licensed, for market values; company annual reports and audited financial statements |
| CashRatio | Cash and cash equivalents divided by total assets, at the level of the company group, as for lnAssets. | Company annual reports and audited financial statements |
| Tangibility | Net property and equipment (fixed assets) divided by total assets, at the level of the company group, as for lnAssets. | Company annual reports and audited financial statements |
| Controls | A row of Table 5.4 that marks whether Age, lnAssets, ROA and DebtRatio, and platform type in the international and pooled columns, are included in the column (Yes) or not (No). | Own tabulation |
| Country FE | A row of Table 5.4 that marks whether the column includes fixed effects for the country of each platform's main market (Yes) or not (No). | Own tabulation |
| Year FE | A row of Tables 5.6 and 5.7 that marks whether the column includes year fixed effects (Yes) or not (No). | Own tabulation |
| Platform FE | A row of Table 5.6 that marks whether the column includes platform fixed effects (Yes) or not (No). | Own tabulation |
| Province FE | A row of Table 5.7 that marks whether the column includes province fixed effects (Yes) or not (No). | Own tabulation |
| Platform type | A row of Table 5.6 that marks whether the column includes the dummy variables OnDemand, Payments, Travel, Freelance and Resale (Yes) or not (No). | Own tabulation |
| Share of the variance of sales growth with seller-count growth | In column (4) of Table 5.7, the covariance of the growth of lnSellers with the growth of lnSales, divided by the variance of the growth of lnSales: the part of the differences in sales growth across provinces that goes with growth in the count of sellers. | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| Indonesia | A dummy variable that equals one for the six Indonesian platforms (Tokopedia, Bukalapak, Blibli, GoTo's on-demand business, GoPay and Shopee Indonesia) and zero for the 26 platforms of the international sample. | Author's classification (Appendix B) |
| Median take-rate change | The median, over a platform's pairs of consecutive years, of the size of the yearly simple percentage change in its take rate; one number per platform (Table B1, Table 5.5 and Table C1). | Company reports |
| OnDemand | A dummy variable that equals one if the platform is an on-demand platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Travel | A dummy variable that equals one if the platform is a travel platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Freelance | A dummy variable that equals one if the platform is a freelance platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Resale | A dummy variable that equals one if the platform is a resale platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Payments | A dummy variable that equals one if the platform is a payments business (GoPay) and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| GDPGrowth | Growth of real gross domestic product of the platform’s main market in year t, in percent; Indonesia’s for the Indonesian platforms (Table C2). | World Bank (2026) |
| Inflation | Growth of consumer prices of the platform’s main market in year t, in percent. In the Indonesian analysis it is Indonesia’s inflation in December, year on year. | World Bank (2026); BPS-Statistics Indonesia for the Indonesian analysis |
| HouseholdGrowth | Growth of real household final consumption expenditure of the platform’s main market in year t, in percent. | World Bank (2026) |
| PolicyRate | The central bank’s policy rate in the platform’s main market, mean of the monthly values in year t, in percent. The euro-area rate is used for Germany. | Bank for International Settlements (2026) |
| Unemployment | The open unemployment rate in August, in percent. | BPS-Statistics Indonesia |
| CCI | The consumer confidence index of Bank Indonesia’s December survey; values above 100 indicate optimism. | Bank Indonesia |
| lnEcomGMV | The natural logarithm of Indonesia’s e-commerce gross merchandise value in US$ billion, as estimated in each year’s e-Conomy SEA report. GMV, gross merchandise value, is the report’s name for transaction value. | Google, Temasek and Bain & Company (2024) |
| Age | The year less the year the platform was founded or launched, for every platform (Table B1 gives each founding year); for the Indonesian platforms, Tokopedia 2009, Gojek 2010 (for GoTo on-demand), Bukalapak 2010, Blibli 2011, Shopee 2015 and GoPay 2016. | Company websites, annual reports and prospectuses |

The captions of the main tables state each table's purpose, its variables and its sample. The details that belong with them are these.

Table 5.1. Wedges and ratios are calculated from unrounded values, so rounded amounts may not add.

Table 5.2. No Indonesian platform is of type Travel, Freelance or Resale, and no international platform is of type Payments, so those rows are zero in that group. The means of the dummy variables are the shares of platform-years of each type. Some values are missing for the first year of a platform, for 2025, and for Tobin's Q where a company had no market value at the end of the year. Winsorizing caps 9 of the 22 Indonesian ecosystem ratios at 39.7 and raises 9 Indonesian take rates to 0.025. Before winsorizing, the Indonesian means are 48.888 for EcoRatio and 0.057 for TakeRate. Winsorizing does not change the medians.

Tables 5.4, 5.6 and 5.7. R² is the share of the variation in the dependent variable that the model explains, and adjusted R² corrects it for the number of regressors.

Table 5.4. RevenueGrowth and TransValueGrowth are winsorized at their 5th and 95th percentiles across all pairs of consecutive years, and ROA and DebtRatio across all platform-years. Nine international pairs lack statements and drop out of the columns with controls.

Tables 5.4 and 5.6. The wild cluster bootstrap reweights each platform's residuals together by +1 or −1 with the null hypothesis imposed; it lists every combination when there are 12 platforms or fewer (64 for the six Indonesian platforms) and draws 9,999 combinations otherwise.

Table 5.5. The permutation tests shuffle the group labels 200,000 times. The Indonesian values lie at the top of the distribution, so the two-sided and one-sided p-values for the means are the same. Welch's two-sided t-test gives p = 0.101 for all platforms and p = 0.146 without Shopee Indonesia.

Table 5.6. EcoRatio and TakeRate are not winsorized in columns (1) to (3), because the pooled cutoffs would change 9 Indonesian values of each. The take rate and its parts are not regressors, because EcoRatio equals one divided by the take rate, minus one. Platform and year fixed effects are not used together, because Age then cannot be separated from them. The bootstrap clusters by platform, but the six Indonesian platforms include three in one company group.

Table 5.7. The t-statistics in columns (1) to (3) have 33 degrees of freedom. Estimating column (4) on the 34 differences gives the same estimates as province and year fixed effects.

## Appendix B. Platforms, samples and windows

The thesis uses one platform sample in Tables 5.2 to 5.6: 206 platform-years of 32 platforms, 22 of the six Indonesian platforms and 184 of the 26 platforms of the international sample. The growth tests of Table 5.4 use the 174 pairs of consecutive years in it (16 Indonesian, 158 international), and columns (4) to (8) the 16, 149 and 165 pairs with complete statements. Table 5.6 uses the 20, 141 and 161 platform-years that have every control. Other samples answer other questions: Table 5.1 sums three platforms in 2023, the quarterly test (Appendix C.1) and the windows of Appendix B.2 use quarterly and company-specific series, the market-value test uses 28 listed platforms (Section 4.3), and Table 5.7 has 34 provinces.

### B.1 The 32 platforms

Each international series covers the whole company, except the commerce segment of Mercado Libre and Rakuten's domestic e-commerce segment, so its coverage is every market in which that business sells. A series spans the years for which both transaction value and revenue were collected from the company's filings, and a missing year is never filled in, so a series can give fewer pairs than its span of years. The main market is the country in which the platform mainly operates: the United States for most US-listed platforms, Nigeria for Jumia, Brazil for Mercado Libre and Argentina for Despegar. The founding year is the year the business was founded or launched, from each company's own description of its history, and it is the basis of Age. For the growth tests and the take-rate moves, a pair is two consecutive years in which the platform's own goods are at most half of its revenue and its reporting scope did not change, so Ozon, whose own goods were most of its revenue in 2021, gives no growth rate and no take-rate move; its change from 2021 to 2022, 0.162, enters only the last row of Table C1. The Indonesian series come from the companies' reports (GoTo Gojek Tokopedia 2023, 2024b, 2025, 2026a, 2026b; PT Global Digital Niaga Tbk 2022, 2023a, 2023b, 2025a, 2025b, 2026a, 2026b; PT Bukalapak.com Tbk 2022a, 2022b, 2023, 2024, 2025), and the international series from each company's annual reports and filings.[^b1sources] Two platforms of earlier drafts are left out: Grab, whose series covers Southeast Asia rather than Indonesia, and Sea, whose series contains Shopee's Indonesian business. Also left out after examination: Dingdong, JD.com, Jumei, Liquidity Services, Newegg and Vipshop, because their own goods are most of revenue in every year; and four platforms that disclose no transaction value (Nebius Group, formerly Yandex; Trip.com; Tuniu; and Uxin).

[^b1sources]: The international series come from these filings, listed in the References under each company's name (Etsy, Inc. 2019–2026; Jumia Technologies AG 2020–2026; MercadoLibre, Inc. 2016–2026; Rakuten Group, Inc. n.d., 2026; Shopify Inc. 2017–2026; Zalando SE n.d., 2023, 2024, 2025, 2026; eBay Inc. 2019–2026; ACV Auctions Inc. 2022–2026; Waitr Holdings Inc. 2019–2023; Alibaba Group Holding Limited 2015–2026; Despegar.com, Corp. 2018–2025; 1stdibs.com, Inc. 2022–2026; Expedia Group, Inc. 2015–2026; Fiverr International Ltd. 2020–2026; GrubHub Inc. 2015–2021; D-Market Electronic Services & Trading 2022–2026; Joint Stock Company Kaspi.kz 2024–2026; MOGU Inc. 2019–2026; Ozon Holdings PLC 2021–2023; PDD Holdings Inc. 2019–2026; RB Global, Inc. 2016–2026; TheRealReal, Inc. 2020–2026; Vivid Seats Inc. 2022–2026; Upwork Inc. 2019–2026; Vacasa, Inc. 2022–2025; Yatra Online, Inc. 2017–2026).

**Table B1. The 32 platforms**

This table lists the 32 platforms of Tables 5.2 to 5.6: the six Indonesian platforms and the 26 platforms of the international sample. For each platform, it gives the type, the main market, the geographic coverage of its series, the first and last year and the number of platform-years (N) in Table 5.2, and the year the platform was founded, the basis of Age. It also gives the mean and the median size of the platform's yearly change in the take rate, as a fraction (0.100 is a change of 10 percent up or down); the median enters Table 5.5. Ozon has one year in Table 5.2 and so no change. Main markets are country codes: Argentina (AR), Brazil (BR), China (CN), Germany (DE), Indonesia (ID), India (IN), Japan (JP), Kazakhstan (KZ), Nigeria (NG), Russia (RU), Turkey (TR) and the United States (US). The type and the main market are my classification from each company's description of its business in its annual report. Years are fiscal years; Mogu and Yatra close their year in March. PT stands for Perseroan Terbatas, an Indonesian limited company. Data are from each company's annual reports, filings and results releases, and, for Shopee's Indonesian share, Momentum Works (2024).

| Platform | Type | Main market | Geographic coverage | Years | N | Mean take-rate change | Median take-rate change | Founded |
|---|---|---|---|---|---:|---:|---:|---:|
| Tokopedia | Marketplace | ID | Indonesia: GoTo's e-commerce segment, run by PT Tokopedia | 2022–2023 | 2 | 0.682 | 0.682 | 2009 |
| Blibli | Marketplace | ID | Indonesia: third-party retail segment, including online travel | 2021–2025 | 5 | 0.945 | 0.224 | 2011 |
| Bukalapak | Marketplace | ID | Indonesia, mainly: the whole group, including Mitra | 2020–2023 | 4 | 0.244 | 0.147 | 2010 |
| GoPay | Payments | ID | Indonesia: GoTo's financial-technology segment; revenue includes lending | 2024–2025 | 2 | 0.219 | 0.219 | 2016 |
| GoTo on-demand | On-demand | ID | Indonesia: rides and deliveries, the years after its exit from Vietnam | 2024–2025 | 2 | 0.077 | 0.077 | 2010 |
| Shopee Indonesia | Marketplace | ID | Indonesia: estimated, Sea's e-commerce segment times an Indonesian share | 2019–2025 | 7 | 0.188 | 0.183 | 2015 |
| 1stDibs | Resale and auctions | US | Worldwide | 2019–2025 | 7 | 0.030 | 0.033 | 2001 |
| ACV Auctions | Resale and auctions | US | United States | 2020–2025 | 6 | 0.159 | 0.168 | 2014 |
| Alibaba | Marketplace | CN | China | 2014–2021 | 8 | 0.179 | 0.236 | 1999 |
| Despegar | Travel and ticketing | AR | Latin America | 2015–2024 | 10 | 0.104 | 0.067 | 1999 |
| eBay | Marketplace | US | Worldwide | 2020–2025 | 6 | 0.043 | 0.028 | 1995 |
| Etsy | Marketplace | US | Worldwide | 2019–2025 | 7 | 0.068 | 0.068 | 2005 |
| Expedia | Travel and ticketing | US | Worldwide | 2014–2025 | 12 | 0.062 | 0.034 | 1996 |
| Fiverr | Freelance | US | Worldwide | 2018–2025 | 8 | 0.066 | 0.056 | 2010 |
| Grubhub | On-demand | US | United States | 2014–2020 | 7 | 0.087 | 0.090 | 2004 |
| Hepsiburada | Marketplace | TR | Turkey | 2019–2024 | 6 | 0.090 | 0.033 | 2000 |
| Jumia | Marketplace | NG | Africa | 2021–2025 | 5 | 0.120 | 0.174 | 2012 |
| Kaspi.kz | Marketplace | KZ | Kazakhstan | 2021–2025 | 5 | 0.158 | 0.078 | 2008 |
| Mercado Libre | Marketplace | BR | Latin America | 2021–2025 | 5 | 0.060 | 0.060 | 1999 |
| Mogu | Marketplace | CN | China | 2017–2025 | 9 | 0.193 | 0.206 | 2011 |
| Ozon | Marketplace | RU | Russia | 2022–2022 | 1 | | | 1998 |
| PDD Holdings | Marketplace | CN | China | 2017–2021 | 5 | 0.400 | 0.135 | 2015 |
| Rakuten | Marketplace | JP | Japan | 2023–2025 | 3 | 0.018 | 0.018 | 1997 |
| RB Global | Resale and auctions | US | Worldwide | 2014–2025 | 12 | 0.116 | 0.062 | 1958 |
| Shopify | Marketplace | US | Worldwide | 2019–2025 | 7 | 0.045 | 0.052 | 2006 |
| The RealReal | Resale and auctions | US | United States | 2017–2025 | 9 | 0.042 | 0.040 | 2011 |
| Upwork | Freelance | US | Worldwide | 2017–2025 | 9 | 0.054 | 0.035 | 2003 |
| Vacasa | Travel and ticketing | US | North and Central America | 2019–2024 | 6 | 0.041 | 0.034 | 2009 |
| Vivid Seats | Travel and ticketing | US | United States and Canada | 2019–2025 | 7 | 0.258 | 0.077 | 2001 |
| Waitr | On-demand | US | United States | 2016–2022 | 7 | 0.130 | 0.107 | 2013 |
| Yatra | Travel and ticketing | IN | India | 2015–2025 | 11 | 0.183 | 0.034 | 2006 |
| Zalando | Marketplace | DE | Europe | 2020–2025 | 6 | 0.019 | 0.020 | 2008 |

Table B1 shows that every Indonesian platform moved its take rate by more than the international median of 0.060 in a typical year, and that a platform's mean move can be far above its median when one year moved a lot, as at Blibli (0.945 against 0.224).

In Table B1, 19 of the 25 international platforms with a change moved their take rate by 10 percent or less in a typical year. The six that moved more include Alibaba (0.236) and Mogu (0.206). GoTo on-demand moved least of the six Indonesian platforms, by 0.077, and Tokopedia's one pair, 0.682, is the largest median move in Table B1.

### B.2 The five windows traced

The take rate's share of a revenue move is the absolute growth divergence D divided by the sum of the absolute growth of transaction value and the absolute D, taken for each pair of consecutive years, with growth as the simple percentage change. Revenue growth equals transaction value growth plus D exactly, so the two parts add up. The same split for the wedge uses the growth of the wedge, which is transaction value times one less the take rate. The medians are 61 percent for the 16 pairs of the six Indonesian platforms and 25 percent for the 158 pairs of the international sample, and for the wedge 6 and 7 percent. A share of the absolute changes is not a share of net growth. The three-part split of a window below is exact only in logs. For a window from year 0 to year 1, ln(R~1~/R~0~) = ln(V~1~/V~0~) + ln(m~1~/m~0~), so the first term is more commerce and the second the change in the take rate. Because m = f − s (equation (5)), the take-rate part splits into a fee part, (f~1~ − f~0~)/m̄, and an incentive part, −(s~1~ − s~0~)/m̄, where m̄ = (m~1~ − m~0~)/ln(m~1~/m~0~) is the logarithmic mean of the two take rates, so the three parts add up exactly. The split is descriptive.

Five windows qualify, because the company disclosed both its gross fees and its incentives, or for Blibli the proxy of Table A1: GoTo on-demand 2022–25 and 2023–25, Tokopedia 2022–23, and Blibli third-party retail 2022–23 and 2022–25. The windows of one platform overlap, so they are not five independent cases, and GoTo's windows begin in years whose data include Vietnam and run across a change in January 2024 from an agency to a principal model for part of its delivery business. Data are from the companies' annual reports and results releases.

### B.3 The Indonesian sample by platform

**Table B2. The Indonesian sample by platform**

This table summarizes the 22 Indonesian platform-years of Tables 5.2 to 5.6 by platform: the years, the number of platform-years (N), what the data are, and the average transaction value, revenue, take rate and ecosystem ratio. Company-reported rows are data for an Indonesian business; company-segment rows are a company segment aligned with Indonesia (Bukalapak's group, Blibli's third-party retail including tiket.com, and GoPay's financial-technology segment, whose revenue includes lending); estimated rows are Shopee's Indonesian business, Sea's regional data times an Indonesian share estimated by Momentum Works. Amounts are in millions of United States dollars (US$ million) at the World Bank's average rate for the year. Data are from company annual reports, audited statements and results releases. The company reports are listed in Appendix B.1. Shopee's rows are estimated from Sea Limited (2018–2026) as described in Section 4.1. Appendix A provides variable definitions in greater detail.

| Platform | Years | N | Data | TransValue (US$ million) | Revenue (US$ million) | TakeRate | EcoRatio |
|---|---|---:|---|---:|---:|---:|---:|
| Blibli | 2021–2025 | 5 | Company segment | 2,704 | 55 | 0.018 | 85.615 |
| Bukalapak | 2020–2023 | 4 | Company segment | 8,886 | 190 | 0.020 | 51.018 |
| GoPay | 2024–2025 | 2 | Company segment | 35,612 | 288 | 0.008 | 125.574 |
| GoTo (on-demand) | 2024–2025 | 2 | Company-reported | 3,970 | 725 | 0.183 | 4.484 |
| Shopee | 2019–2025 | 7 | Estimated | 19,875 | 2,067 | 0.094 | 11.032 |
| Tokopedia | 2022–2023 | 2 | Company-reported | 17,363 | 338 | 0.020 | 53.029 |

Table B2 shows that the take rates of the six Indonesian platforms range from 0.008 at GoPay to 0.183 at GoTo on-demand.

### B.4 The Indonesian sample by year

This section describes the Indonesian sample of Tables 5.2 to 5.6: 22 platform-years of the six Indonesian platforms, including Shopee's Indonesian business, between 2019 and 2025. Fifteen are company data for an Indonesian business or segment, and Shopee's seven are estimated at an Indonesian share (Table B2); the 2019 share equals the 2020 share, and the 2021 share is the average of 2020 and 2022. GoTo's on-demand data for 2022 and 2023, which include Vietnam, are excluded. Figure B1 shows the 22 platform-years by year, with Shopee's estimated rows marked. GoPay's two rows are the payment volume and revenue of GoTo's financial-technology segment, whose revenue includes lending. Table C2 repeats column (1) of Table 5.6 without them and without Shopee.

![Figure B1](figures/figB1_indonesia_sample_v2.png)

**Figure B1. The Indonesian sample by year.** This figure shows how the 22 Indonesian platform-years of Tables 5.2 to 5.6 are spread over time and how far the take rates of the six platforms differ. Panel A shows the aggregate transaction value of the platforms in the sample in each year, in US$ billion, with the number of platform-years (N) in parentheses; the hatched part is Shopee's estimated Indonesian transaction value. Panel B shows the take rate of each platform on a log scale, so that equal distances are equal percentage changes; Shopee's line is dashed because it is estimated, and its take rate equals Sea's regional one. The make-up of the sample changes over time: Tokopedia's segment data end in 2023, GoTo's on-demand business enters in 2024, after the years that include Vietnam, and GoPay also enters in 2024.  The aggregate in Panel A adds reported measures that can overlap, since payments through GoPay can include purchases on Tokopedia or Gojek, so it shows the make-up of the sample and not total commerce. Data are from company annual reports, results releases and filings, and from Momentum Works (2024) for Shopee's Indonesian share.

## Appendix C. The checks on the tests of Hypothesis 1, on the regressions and on Hypothesis 2

### C.1 The checks on the take-rate comparison

**Table C1. Checks on the comparison of take-rate moves**

This table repeats the comparison of Table 5.5 under other samples. Each row gives the mean and the median of the platforms' yearly take-rate moves for the Indonesian platforms and the international sample, the two-sided permutation p-value for the difference in means and the one-sided permutation p-value for the ratio of the medians. The yearly move is each platform's median size of the simple percentage change in its take rate, as a fraction. The first two rows repeat the means of Table 5.5 and add the medians; the next five drop one Indonesian platform at a time; the next two compare marketplaces only, the four Indonesian marketplaces (Tokopedia, Blibli, Bukalapak and Shopee Indonesia) against the 12 international ones; the next two drop the 8 international platforms that book shopper discounts as marketing costs, or keep only the 11 that deduct them from revenue as the Indonesian platforms do; the next row uses each platform's mean yearly move instead of its median; and the last row adds Ozon's change from 2021 to 2022, whose first year is outside the sample (Appendix B.1). The analysis is exploratory. Data are from company filings and, for Shopee's Indonesian share, Momentum Works (2024). Appendix A provides variable definitions in greater detail.

| Check | Mean, Indonesian | Mean, international | *p*, difference in means | Median, Indonesian | Median, international | Ratio of medians | *p*, ratio of medians |
|---|---:|---:|---:|---:|---:|---:|---:|
| Main test, 6 against 25 (Table 5.5) | 0.255 | 0.078 | 0.001 | 0.201 | 0.060 | 3.347 | 0.003 |
| Without Shopee Indonesia (Table 5.5) | 0.270 | 0.078 | 0.002 | 0.219 | 0.060 | 3.643 | 0.003 |
| Without Blibli | 0.261 | 0.078 | 0.004 | 0.183 | 0.060 | 3.051 | 0.012 |
| Without Bukalapak | 0.277 | 0.078 | 0.001 | 0.219 | 0.060 | 3.643 | 0.003 |
| Without GoPay | 0.263 | 0.078 | 0.003 | 0.183 | 0.060 | 3.051 | 0.012 |
| Without GoTo on-demand | 0.291 | 0.078 | <0.001 | 0.219 | 0.060 | 3.643 | 0.003 |
| Without Tokopedia | 0.170 | 0.078 | 0.005 | 0.183 | 0.060 | 3.051 | 0.012 |
| Marketplaces only, 4 against 12 | 0.309 | 0.092 | 0.010 | 0.204 | 0.064 | 3.173 | 0.036 |
| Marketplaces without Shopee, 3 against 12 | 0.351 | 0.092 | 0.017 | 0.224 | 0.064 | 3.496 | 0.050 |
| Without the 8 that book discounts as costs | 0.255 | 0.069 | <0.001 | 0.201 | 0.060 | 3.347 | <0.001 |
| Only the 11 that deduct discounts | 0.255 | 0.081 | 0.003 | 0.201 | 0.077 | 2.591 | 0.005 |
| Platform means instead of medians | 0.392 | 0.109 | 0.003 | 0.231 | 0.087 | 2.663 | 0.008 |
| With Ozon, 6 against 26 | 0.255 | 0.081 | 0.001 | 0.201 | 0.061 | 3.301 | 0.002 |

Table C1 shows that the Indonesian platforms moved their take rates 2.6 to 3.6 times as much as the international sample at the median in every check, and that the difference in means is significant at the 5% level in every row. With Ozon among the international marketplaces, the marketplace ratio is 2.978 (not tabulated).

The quarterly test, registered before it was run (test Q1 in Table D1), compares Grab on-demand, GoTo on-demand and Blibli against Sea, Airbnb, Booking, DoorDash, eBay, Etsy, Lyft and Uber, with each pair of quarters compared with the same quarter a year earlier. The median size of the quarterly take-rate move is 0.074 in the first group and 0.049 in the second, and the one-sided Mann–Whitney test (Mann and Whitney 1947) gives p = 0.188, so the quarterly test does not reject proportional growth. Airbnb and Booking use trailing four-quarter sums because they book revenue at check-in. DoorDash pairs ending in 2025Q4 or later are dropped because of an acquisition. The quarterly data come from each company's quarterly results releases (Airbnb, Inc. 2021–2026; Booking Holdings Inc. 2019–2026; DoorDash, Inc. 2021–2026; eBay Inc. 2019–2026; Etsy, Inc. 2019–2026; GoTo Gojek Tokopedia 2022–2026; Grab Holdings Limited 2022–2026; Lyft, Inc. 2020–2026; PT Global Digital Niaga Tbk 2023–2026; Sea Limited 2018–2026; Uber Technologies, Inc. 2019–2026).

The comparison in points of the take rate (exploratory, not tabulated) gives a median yearly change of 0.68 points for the six Indonesian platforms and 0.97 points for the 25 platforms of the international sample with a pair of years in the panel, Mann–Whitney two-sided p = 0.268, and a median take rate across platforms of 2.1 percent against 17.3 percent (Figure 5.1).

### C.2 Sampling error and the provinces (exploratory)

Across the 34 provinces, count growth had a rank correlation of 0.096 with the share of new sellers, not statistically significant, and 0.352 with growth in sample size, significant at the 5% level. In 23 provinces count growth exceeded what entry can explain, and these provinces carry 98.5 percent of the increase. The standard error of the national count implied by BPS's published relative standard errors is about 1.4 percent. The 306 thousand sellers that first-time entry does not explain are about 4.6 times the standard error of the change, and 2.3 times if the true error were twice as large.

### C.3 Checks on the growth slope and on the determinants (exploratory)

**Table C2. Checks on Table 5.6**

This table lists the checks on Table 5.6. The first six rows give the coefficient on Indonesia in the pooled columns (7) and (8) with its robust p-value and its wild-bootstrap p-value, clustered by platform. The next six rows repeat column (1) for the Indonesian platforms without Shopee Indonesia, whose rows are estimated, and without GoPay, whose rows are payments rather than purchases, and give the coefficient on Age. The next six rows repeat columns (7) and (8) without Shopee Indonesia. The next nine rows repeat column (7) with the growth, inflation, household spending growth and policy rate of each platform's main market (Indonesia's for the Indonesian platforms), with a term for the Indonesian platforms from 2023, the year of Indonesia's new platform rules, and on the years up to 2022, before those rules. The next four rows repeat column (1) of Panel C for the Indonesian platforms with Indonesian inflation and one measure of the Indonesian market at a time: GDPGrowth, Unemployment, the consumer confidence index of Bank Indonesia (CCI) or lnEcomGMV (the e-Conomy estimate of online sales value). The next two rows repeat column (1) of Panels B and C with the ecosystem ratio and the take rate winsorized at the pooled cutoffs. The next three rows repeat column (1) with the type dummies OnDemand and Payments, each of which stands for one Indonesian platform. The last three rows repeat column (1) without GoTo's on-demand business. Except in the two winsorized rows, EcoRatio and TakeRate are not winsorized in the Indonesian rows; they are winsorized as in Table 5.2 in the pooled rows. The analysis is exploratory. Data are from company filings, the London Stock Exchange Group (2026), the World Bank (2026), the Bank for International Settlements (2026), BPS, Bank Indonesia, Google, Temasek and Bain & Company (2024) and, for Shopee's Indonesian share, Momentum Works (2024). Appendix A provides variable definitions in greater detail. A blank cell means that the statistic was not computed for that row. The stars use robust standard errors. ∗∗∗, ∗∗, and ∗ correspond to statistical significance at the 1%, 5%, and 10% levels, respectively.

| Check | Dependent variable | Coefficient | *p*, robust | Wild-bootstrap *p* | Observations |
|---|---|---:|---:|---:|---:|
| Indonesia, column (7) | lnWedge | −0.799∗∗∗ | <0.001 | 0.243 | 161 |
| Indonesia, column (8), year FE | lnWedge | −0.807∗∗∗ | <0.001 | 0.280 | 161 |
| Indonesia, column (7) | EcoRatio | 7.979∗∗ | 0.011 | 0.359 | 161 |
| Indonesia, column (8), year FE | EcoRatio | 8.286∗∗ | 0.010 | 0.369 | 161 |
| Indonesia, column (7) | TakeRate | −0.061∗∗∗ | <0.001 | 0.048 | 161 |
| Indonesia, column (8), year FE | TakeRate | −0.084∗∗∗ | <0.001 | 0.041 | 161 |
| *Age*, column (1), without Shopee Indonesia | lnWedge | −0.349∗∗∗ | <0.001 | 0.375 | 13 |
| *Age*, column (1), without Shopee Indonesia | EcoRatio | −22.615∗∗∗ | <0.001 | 0.438 | 13 |
| *Age*, column (1), without Shopee Indonesia | TakeRate | 0.022∗∗∗ | 0.006 | 0.500 | 13 |
| *Age*, column (1), without GoPay | lnWedge | −0.086 | 0.409 | 0.688 | 18 |
| *Age*, column (1), without GoPay | EcoRatio | −8.513∗∗ | 0.031 | 0.188 | 18 |
| *Age*, column (1), without GoPay | TakeRate | 0.021∗∗∗ | 0.010 | 0.312 | 18 |
| Indonesia, column (7), without Shopee Indonesia | lnWedge | −0.243 | 0.175 | 0.620 | 154 |
| Indonesia, column (8), year FE, without Shopee Indonesia | lnWedge | −0.218 | 0.281 | 0.671 | 154 |
| Indonesia, column (7), without Shopee Indonesia | EcoRatio | 17.147∗∗∗ | <0.001 | 0.045 | 154 |
| Indonesia, column (8), year FE, without Shopee Indonesia | EcoRatio | 17.889∗∗∗ | <0.001 | 0.061 | 154 |
| Indonesia, column (7), without Shopee Indonesia | TakeRate | −0.086∗∗∗ | <0.001 | 0.051 | 154 |
| Indonesia, column (8), year FE, without Shopee Indonesia | TakeRate | −0.115∗∗∗ | <0.001 | 0.055 | 154 |
| Indonesia, column (7), with GDPGrowth, *Inflation*, HouseholdGrowth and PolicyRate | lnWedge | −0.917∗∗∗ | <0.001 | 0.191 | 144 |
| Indonesia, column (7), with a term for the Indonesian platforms from 2023 | lnWedge | −0.943∗∗∗ | <0.001 | 0.278 | 161 |
| Indonesia, column (7), years up to 2022 only | lnWedge | −0.868∗∗∗ | 0.003 | 0.352 | 100 |
| Indonesia, column (7), with GDPGrowth, *Inflation*, HouseholdGrowth and PolicyRate | EcoRatio | 5.873∗∗ | 0.046 | 0.442 | 144 |
| Indonesia, column (7), with a term for the Indonesian platforms from 2023 | EcoRatio | 9.222∗∗ | 0.045 | 0.289 | 161 |
| Indonesia, column (7), years up to 2022 only | EcoRatio | 10.465∗∗ | 0.028 | 0.248 | 100 |
| Indonesia, column (7), with GDPGrowth, *Inflation*, HouseholdGrowth and PolicyRate | TakeRate | −0.043∗∗∗ | 0.005 | 0.040 | 144 |
| Indonesia, column (7), with a term for the Indonesian platforms from 2023 | TakeRate | −0.075∗∗∗ | <0.001 | 0.056 | 161 |
| Indonesia, column (7), years up to 2022 only | TakeRate | −0.069∗∗∗ | <0.001 | 0.059 | 100 |
| *Age*, column (1), with *Inflation* and GDPGrowth | TakeRate | 0.018∗∗ | 0.013 |  | 20 |
| *Age*, column (1), with *Inflation* and *Unemployment* | TakeRate | 0.018∗∗∗ | 0.005 |  | 20 |
| *Age*, column (1), with *Inflation* and *CCI* | TakeRate | 0.019∗∗∗ | 0.009 |  | 20 |
| *Age*, column (1), with *Inflation* and lnEcomGMV | TakeRate | 0.018∗∗ | 0.017 |  | 20 |
| *Age*, column (1), EcoRatio and TakeRate winsorized as in the pooled columns | EcoRatio | −3.340∗∗ | 0.016 | 0.344 | 20 |
| *Age*, column (1), EcoRatio and TakeRate winsorized as in the pooled columns | TakeRate | 0.016∗∗ | 0.028 | 0.344 | 20 |
| *Age*, column (1), with type dummies | lnWedge | 0.082∗∗ | 0.025 | 0.188 | 20 |
| *Age*, column (1), with type dummies | EcoRatio | −9.198∗∗ | 0.042 | 0.156 | 20 |
| *Age*, column (1), with type dummies | TakeRate | 0.004 | 0.169 | 0.562 | 20 |
| *Age*, column (1), without GoTo on-demand | lnWedge | −0.120∗ | 0.079 | 0.688 | 18 |
| *Age*, column (1), without GoTo on-demand | EcoRatio | −20.318∗∗∗ | <0.001 | 0.062 | 18 |
| *Age*, column (1), without GoTo on-demand | TakeRate | 0.006∗∗∗ | 0.003 | 0.250 | 18 |

Table C2 shows that the Indonesian platforms keep a smaller share of each sale under the wild bootstrap as well, also with the home-market variables (5% level) and with the term from 2023, on the years up to 2022 or without Shopee Indonesia (10% level); that their higher ecosystem ratio is significant with robust errors only, except without Shopee Indonesia, where it reaches the 5% level in column (7) and the 10% level in column (8) under the wild bootstrap; and that the coefficient on Age keeps its sign without Shopee Indonesia, without GoPay, with the Indonesian market variables (take rate only) and with winsorized values, but is not significant at the 5% level under the wild bootstrap in any row where it was computed. For the take rate, however, its size rests largely on GoTo's on-demand business: it is 0.006 without that platform, and with the two type dummies it is 0.004 and not significant even with robust errors, while the coefficient for the wedge turns positive.

**Table C3. Checks on the growth slope**

This table repeats column (1) of Table 5.4, the growth slope of the Indonesian platforms, dropping one platform at a time. Each row gives the slope on TransValueGrowth with its robust standard error, the number of pairs (N), and the p-values of a test that the slope equals one, with robust errors and from the wild cluster bootstrap, clustered by platform. The analysis is exploratory. Data are from company filings and, for Shopee's Indonesian share, Momentum Works (2024). Appendix A provides variable definitions in greater detail.

| Sample | Slope on TransValueGrowth | Std. error | N | *p*, slope equal to 1 | Wild-bootstrap *p*, slope equal to 1 |
|---|---:|---:|---:|---:|---:|
| All six Indonesian platforms (Table 5.4, column (1)) | 0.650 | 0.309 | 16 | 0.256 | 0.625 |
| Without Blibli | 1.001 | 0.184 | 12 | 0.994 | 0.938 |
| Without Bukalapak | 0.666 | 0.329 | 13 | 0.311 | 0.750 |
| Without GoPay | 0.649 | 0.309 | 15 | 0.257 | 0.625 |
| Without GoTo on-demand | 0.619 | 0.310 | 15 | 0.220 | 0.562 |
| Without Shopee Indonesia | 0.329 | 0.225 | 10 | 0.003 | 0.250 |
| Without Tokopedia | 0.701 | 0.331 | 15 | 0.366 | 0.688 |

Table C3 shows that a slope of one is rejected only without Shopee Indonesia, and then with robust errors but not under the wild bootstrap.

### C.4 The accounting of the 2023 rise in the count (exploratory)

The weighted totals of the two survey files rise by 819 thousand sellers from 2022 to 2023 (BPS's published counts give 821 thousand; BPS 2025a). Net entry, the sellers who began in 2023 less those who stopped, covers 63 percent of the rise if no seller stopped and 44 percent if sellers stopped at 5 percent a year. The rest are sellers with an earlier start year who were newly counted: they outnumber the whole 2022 count by about 306 thousand, 37 percent of the rise, and the 2022 sellers still selling by about 458 thousand if sellers stopped at 5 percent a year, 56 percent of the rise.

The same files size the 2023 rise in online sales value. Giving each kind of seller its typical size in the 2023 file (activity year 2022), new sellers account for 25 to 30 percent of the rise and the extra earlier sellers, sized like chat and social sellers, for 15 to 17 percent, which leaves 53 to 59 percent unaccounted for at these sizes. If the extra sellers and their sales are taken out of the 2023 statistics, the number of businesses grows by 17 percent and sales per business by 14 to 15 percent when no seller stopped, and by 12 percent and 16 to 17 percent when sellers stopped at 5 percent a year. Taking out the sellers but keeping their sales gives 17 against 20 percent and 12 against 25 percent. Returners equal to 10 to 15 percent of the 2022 count would remove the unexplained part of the count, a scenario and not an estimate. Data are from the BPS survey files, weighted.

### C.5 The market-value test, as registered in logs and with simple percentage changes

**Table C4. The market-value test, as registered in logs and with simple percentage changes**

This table reports the market-value test of Section 5.3 in the log changes with which it was registered, beside the simple percentage changes of Section 5.3. Each row gives β~V~, the coefficient on TransValueGrowth, β~m~, the coefficient on TakeRateGrowth, their gap, and one-sided p-values that β~V~ is larger than β~m~ and that β~V~ is above zero. The first row of each pair is the registered version in logs; the second is the simple percentage change of Section 5.3, which is exploratory. Winsorized rows set each change to its 5th and 95th percentiles. Obs. is the number of platform-years. Year effects are included, and standard errors are clustered by company. The main sample is the 28 listed platforms with year-end market values: ACV Auctions, Airbnb, Alibaba, Booking Holdings, Bukalapak, DoorDash, eBay, Etsy, Expedia, Fiverr, Grubhub, Hepsiburada, Jumia, Kaspi.kz, Lyft, Mogu, PDD Holdings, RB Global, Shopify, 1stDibs, The RealReal, Uber, Upwork, Vacasa, Vivid Seats, Waitr, Yatra and Zalando. The second run adds the segment series of Blibli, GoTo, Grab, Rakuten, Sea (Shopee) and Mercado Libre; it is not the main test, because it pairs segment data with whole-company market values. Data are from the London Stock Exchange Group (LSEG) for market values, and transaction value and revenue are from the filings listed in Appendix B.1 and from Airbnb, Inc. (2021–2026), Booking Holdings Inc. (2019–2026), DoorDash, Inc. (2021–2026), Lyft, Inc. (2020–2026) and Uber Technologies, Inc. (2019–2026). Appendix A provides variable definitions in greater detail.

| Sample | Version | Platforms | Obs. | β~V~ | β~m~ | Gap | *p*, gap above zero | *p*, β~V~ above zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Main sample | Logs (registered) | 28 | 138 | 0.600 | 0.334 | 0.266 | 0.202 | 0.002 |
| Main sample | Simple change | 28 | 138 | 0.477 | 0.447 | 0.031 | 0.485 | 0.016 |
| Main sample, winsorized | Logs (registered) | 28 | 138 | 0.872 | 0.473 | 0.399 | 0.162 | <0.001 |
| Main sample, winsorized | Simple change | 28 | 138 | 0.827 | 0.682 | 0.146 | 0.388 | 0.001 |
| Second run, with segments | Logs (registered) | 34 | 162 | 0.630 | 0.071 | 0.559 | 0.004 | <0.001 |
| Second run, with segments | Simple change | 34 | 162 | 0.301 | 0.001 | 0.300 | 0.222 | 0.197 |

Table C4 shows that market value moves with transaction value in every row except the second run with simple changes (p = 0.197), and that whether the two coefficients differ depends on the sample and on how growth is measured.

### C.6 The three platforms of Table 5.1 under other assumptions

**Table C5. The take rate of the three platforms under other assumptions**

This table investigates how far the take rate of the three platforms in Table 5.1 depends on two assumptions. It reports TransValue, Revenue, Wedge and TakeRate for the three platforms together, in billions of United States dollars (US$) and, for TakeRate, as a fraction. The take rate assumed for Shopee in Indonesia is 0.090, 0.100, 0.101 (Sea's rate for its marketplace as a whole) or 0.115 (Sea's rate for all of its e-commerce). The transaction value of Grab in Indonesia is computed from Grab's company-wide ratio of revenue to transaction value or from its on-demand ratio. Tokopedia is as in Table 5.1. Data are obtained from company filings and from Momentum Works (2024), as quoted by Setyowati (2024). Appendix A provides variable definitions in greater detail.

| TakeRate assumed for Shopee | Grab TransValue computed from | TransValue | Revenue | Wedge | TakeRate |
|---:|:---|---:|---:|---:|---:|
| 0.090 | Company-wide ratio | 43.233 | 2.947 | 40.285 | 0.068 |
| 0.090 | On-demand ratio | 42.424 | 2.947 | 39.477 | 0.069 |
| 0.100 | Company-wide ratio | 43.233 | 3.162 | 40.070 | 0.073 |
| 0.100 | On-demand ratio | 42.424 | 3.162 | 39.261 | 0.075 |
| 0.101 | Company-wide ratio | 43.233 | 3.176 | 40.057 | 0.073 |
| 0.101 | On-demand ratio | 42.424 | 3.176 | 39.248 | 0.075 |
| 0.115 | Company-wide ratio | 43.233 | 3.485 | 39.747 | 0.081 |
| 0.115 | On-demand ratio | 42.424 | 3.485 | 38.939 | 0.082 |

Table C5 shows that TakeRate of the three platforms stays between 0.068 and 0.082, and Wedge between US$38.939 and US$40.285 billion, in every combination of the two assumptions.

### C.7 The second hypothesis in the national statistics and across provinces

**Table C6. The split of online sales growth**

This table investigates whether national online sales grew mainly because more businesses sold online or because each business sold more. OnlineSalesGrowth, SellerCountGrowth and SalesPerBusinessGrowth are simple percentage changes in percent, and CountLead is SellerCountGrowth less SalesPerBusinessGrowth in percentage points. The split is arithmetic, not a statistical test. Panel A uses the published statistics of Badan Pusat Statistik (BPS), Statistics Indonesia; BPS published two counts of 2023 sellers, and the 2023 to 2024 rows use each. Panel B, which is exploratory, repeats the 2022 to 2023 split without the sellers newly counted in 2023: more sellers said they began before 2023 than the 2022 count can hold, and the extra ones are treated as reached by wider survey coverage and removed, with their sales. Its first row assumes that no seller stopped selling, the second that sellers stopped at about 5 percent a year, the rate at which one cohort shrank between the 2020 and 2022 surveys. Each range spans the low and the high reading of BPS's sales brackets; the count of sellers has one value. Data are from BPS (2025a, 2025b) and the BPS survey files, weighted. Appendix A provides variable definitions in greater detail.

*Panel A. Published statistics*

| Period | OnlineSalesGrowth | SellerCountGrowth | SalesPerBusinessGrowth | CountLead |
|---|---:|---:|---:|---:|
| 2022 to 2023 | 40.596 | 27.400 | 10.358 | 17.042 |
| 2023 to 2024, first count for 2023 | 17.083 | 15.307 | 1.540 | 13.767 |
| 2023 to 2024, other count for 2023 | 17.083 | 11.842 | 4.686 | 7.156 |

*Table C6 (continued). Panel B. 2022 to 2023 with the newly counted earlier sellers taken out*

| Assumption | OnlineSalesGrowth | SellerCountGrowth | SalesPerBusinessGrowth | CountLead |
|---|---:|---:|---:|---:|
| No seller stopped | 33.804 to 34.678 | 17.200 | 14.168 to 14.913 | 2.287 to 3.032 |
| Sellers stopped at about 5 percent a year | 30.416 to 31.725 | 12.111 | 16.327 to 17.495 | −5.384 to −4.216 |

Table C6 shows that the count of sellers grew faster than sales per business in every published period, and that once the newly counted earlier sellers are taken out with their sales, the count grows 2 to 3 percentage points faster than sales per business if no seller stopped and 4 to 5 percentage points slower if sellers stopped at about 5 percent a year.

**Table C7. Table 5.7, column (4), under six readings of the sales values**

This table repeats column (4) of Table 5.7, the regression of provincial sales growth from 2020 to 2022 on the growth of the count of sellers and of trades per seller, under six readings of BPS's sales brackets: the 2020 values read as online sales brackets (A) or as revenue brackets times the online share (B), each with the low, middle and high amount of every bracket. Each row gives the coefficient on lnSellers with its standard error and p-value, the coefficient on lnTradesPerSeller, the p-value of a test that the coefficient on lnSellers equals one, and the share of the variance of sales growth across provinces that goes with growth in the count of sellers. The middle reading A is the one in Table 5.7. The analysis is exploratory. Standard errors (in parentheses) are heteroskedasticity-robust. They are in the third form (HC3), which corrects for small samples (MacKinnon and White 1985). Data are from the survey files of Badan Pusat Statistik (BPS), Statistics Indonesia. Appendix A provides variable definitions in greater detail. ∗∗∗, ∗∗, and ∗ correspond to statistical significance at the 1%, 5%, and 10% levels, respectively.

| Reading of 2020 | Bracket values | lnSellers | *p*-value | *p*, lnSellers equal to 1 | lnTradesPerSeller | Share of variance |
|---|---|---:|---:|---:|---:|---:|
| A | Low | 1.475∗∗ (0.540) | 0.010 | 0.386 | 0.154 | 0.208 |
| A | Mid | 1.647∗∗∗ (0.562) | 0.006 | 0.258 | 0.176 | 0.188 |
| A | High | 1.740∗∗ (0.762) | 0.029 | 0.339 | 0.220 | 0.124 |
| B | Low | 1.478∗∗ (0.576) | 0.015 | 0.413 | 0.269 | 0.181 |
| B | Mid | 1.411∗∗∗ (0.495) | 0.008 | 0.413 | 0.279 | 0.184 |
| B | High | 1.577∗∗ (0.728) | 0.038 | 0.434 | 0.401 | 0.119 |

Table C7 shows that the coefficient on lnSellers is between 1.41 and 1.74 and significant at the 5% level in every reading, that none of the coefficients can be told from one, and that growth in the count of sellers goes with 12 to 21 percent of the variance of sales growth.

## Appendix D. Registered tests and their outcomes

**Table D1. Registered tests and their outcomes**

This table lists every registered test with what it predicted, when it was registered and what happened. Rp is the Indonesian rupiah. The first column is the label under which each test was registered, for example RBI = the comparison with Bank Indonesia's statistic. BPS is Badan Pusat Statistik (BPS), Statistics Indonesia. A registered test was written down and dated before the data it concerns were opened. The dates are those of the commits in the registration file, which holds the exact wording and thresholds. Sources: the dated registration files and the result files in the project's code archive.

| Test | What it predicted | Registered | Outcome |
|---|---|---|---|
| E1 | Sellers without financial statements hold a smaller share of online value than of the count | 2 Oct 2026 | Holds, as a range (25.7 to 40.4 percent of value against 79.3 percent of the count) |
| E2 | The marketplace share of online value in 2022 is above the published 2023 statistic | 2 Oct 2026 | Holds, as a range (22.6 to 25.6 percent) |
| E2b, E2c | Marketplace use did not rise between 2020 and 2024 | 2 Oct and 3 Oct 2026 | Holds (21.6, 19.8, 17.8 and 17.2 percent) |
| E3 | Shopee reaches at least as many sellers as Tokopedia | 2 Oct 2026 | Holds (7.5 against 2.2 percent of all sellers) |
| E4 | Entrants use chat or social media at least as often as earlier sellers | 2 Oct 2026 | Holds, with no power (nearly everyone uses them) |
| E5 | At least 21.5 percent of 2023 sellers began in 2023 (the entry test) | 2 Oct 2026 | Falsified (13.453 percent). Disclosure: BPS's 2024 publication, held at registration, has a table of 2024 sellers by start year; if the seller population were stable from 2023 to 2024, it would cap the 2023 share near 18 percent. The table was first used on 8 Oct, after the test ran on 7 Oct |
| E6 | The median change in sales of sellers already online is at most 10.358 percent | 2 Oct 2026 | Holds (median 0 percent) |
| E7 | The share of value held by sellers without statements fell by at most 5 points from 2020 to 2022 | 3 Oct 2026 | Falsified, narrowly, on the online-sales bracket measure (5.8 points); holds when 2020 online sales are revenue times the online-sales share (3.3 points) |
| E8 | Sellers with revenue of about US$20,000 a year (Rp300 million) or more hold over half of marketplace value | 3 Oct 2026 | Holds (92.2 percent, middle scenario, an upper bound) |
| RBI | The marketplace part sold to final consumers is below Bank Indonesia's 2022 statistic | 3 Oct 2026 | Holds in the low (0.158) and middle (0.676) scenarios; fails in the high one (1.619) |
| W1, W2 | Unregistered firms using social media keep written records and take digital payments more often | 3 Oct 2026 | Hold (29.9 against 12.3 percent; 11.5 against 2.7 percent) |
| W3 | Their mean annual sales are below about US$6,600 a year (Rp100 million) | 3 Oct 2026 | Falsified (mean about US$7,300 (Rp111 million); median about US$4,000 (Rp60 million)) |
| F1, F2 | Formal firms with a website take more e-payments and file taxes online more often | 3 Oct 2026 | Hold |
| F3 | More than one third of formal firms have neither a website nor online tax filing | 3 Oct 2026 | Holds (39.9 percent), after a disclosed coding fix: the first run took the answer codes as 1 = yes and 2 = no, but the questionnaire codes 2 as "yes, partially" and 3 as no; the first run gave 13.0 percent |
| X3 | Indonesia's share of firms with neither is the highest of the countries compared | 3 Oct 2026 | Withdrawn as a test (addendum of 16 Oct 2026): published e-filing shares seen at registration already capped every other country below Indonesia. Reported as descriptive (Malaysia 9.1, Thailand 8.7) |
| X2 | Firms with a website file taxes online more often, in at least 3 of 4 countries | 3 Oct 2026 | Holds in 4 of 4 |
| Q1 | The test of H1 with quarterly pairs rejects proportional growth, the registered form of H1 | 7 Oct 2026, before it was run, but after the quarterly series had been built and the annual result was known, so it is a robustness check | Falsified (p = 0.188) |
| M1 | Markets value growth from more transactions more than growth from a higher take rate | 8 Oct 2026, before the market values were pulled | Not supported in the main sample (p = 0.202) and with extreme values winsorized (p = 0.162); holds in the second run of 34 platforms in logs (p = 0.004) but not with simple percentage changes (p = 0.222), and that run mixes segment data with whole-company values |
| M2 | Market value moves with transaction value | 8 Oct 2026 | Holds (p = 0.002) |
| L (P1 to P3) | Large take-rate moves driven by discounts occur only where incentives are at least as large as revenue, that is, where L, incentives divided by revenue, is 1 or more; P1 to P3 are the three parts of this prediction | 2 Oct 2026 | Thin support out of sample: P1 holds on 2 of 2 cases; P3 fails at the main threshold (median move 0.117 against 0.100); rank correlation 0.195, not statistically significant |
| Marketplace tax start | The tax start slips again | 2 Oct 2026 | Withdrawn: collection began on 1 Oct 2026, before the prediction was registered (addendum of 15 Oct 2026) |

Table D1 shows that the entry test (E5) failed and that most registered predictions held: 12 held, 5 failed or were not supported, 2 gave a mixed result and 2 were withdrawn.

## Appendix E. The values behind the 2023 comparison and Figures 5.4 and 5.5

**Growth in 2023, percent (Section 5.4).** Household spending +9.4; Tokopedia transaction value −8.9; GoTo on-demand transaction value −10.5 (rests on an estimated 2022 value); Bank Indonesia e-commerce −4.7; Momentum Works marketplace estimate +3.5 (calculated from its published levels; its 2024 release states 3.7); Bukalapak transaction value +6.9; Blibli third-party retail transaction value +34.7; Tokopedia revenue +53.2; BPS e-commerce value +40.6; BPS online sellers +27.4. Sources: company filings, Bank Indonesia, BPS, Momentum Works and the national accounts (household spending).

**Who the extra sellers were, percent (Figure 5.4).** Share of the 2022 count and share of the extra count: business opened before 2010, 18.3 and 40.5; owner aged 50 or over, 28.9 and 41.2; outside Java, 23.6 and 36.3; food and lodging or making goods, 38.5 and 53.0. Source: BPS e-commerce survey files (licensed).

**Marketplace use and financial statements, percent of sellers (Figure 5.5).** Marketplace use: 21.6 (2020), 19.8 (2022), 17.8 (2023), 17.2 (2024, published). Complete financial statements: 23.5 (2020), 20.7 (2022), 15.2 (2023). Source: BPS e-commerce survey files (licensed) and BPS publications.

In each figure, a legend or label names every color.

## Appendix F. Indonesia’s recent rules

**Table F1. Indonesia’s recent rules and what each acts on**

This table lists each recent Indonesian rule that bears on the statistics the thesis measures; BPS is Badan Pusat Statistik (BPS), Statistics Indonesia, and decree numbers are given as issued. For each rule it gives what the rule does, which part of the statistics it acts on and the status of the legal text when this thesis was written. Amounts in rupiah (Rp) are given in brackets after the US dollar amount. Rupiah are converted at the 2024 rate, except the exemption of the marketplace tax, which is converted at the 2022 rate to match the survey year. Sources: the legal texts (BPS-Statistics Indonesia 2023; Government of the Republic of Indonesia 2026; Ministry of Finance of the Republic of Indonesia 2025; Ministry of Trade of the Republic of Indonesia 2023, 2026). The texts behind the commission cap were not public; its terms come from GoTo Gojek Tokopedia (2026c) and CNN Indonesia (2026b).

| Rule | What it does | What it acts on | Status of the text |
|---|---|---|---|
| Commission cap (Transport Minister Decree KP-PHB 532/2026; Presidential Regulation 27/2026) | Caps the commission on two-wheel passenger trips at 8 percent from 1 July 2026 | The fee rate, for one service | Decree in force from July 2026; presidential regulation announced 8 October 2026; neither text public when this thesis was written |
| Discount rule (Trade Minister Regulation 19/2026, Art. 18) | Requires every online trade operator, including ride-hailing apps that sell goods, to prevent repeated price subsidies that hurt local products and endless below-cost discounts | The incentive rate | Primary text read |
| Marketplace tax (Finance Minister Regulation 37/2025) | Designated marketplaces collect 0.5 percent of domestic sellers' gross sales; individuals with sales up to about US$34,000 a year (Rp500 million) are exempt; every seller gives a tax number or national identity number | Sellers' sales inside marketplaces | Primary text read; collected by Shopee, Tokopedia, Lazada and Blibli since 1 October 2026 |
| Small-business final tax (Government Regulation 20/2026) | Keeps a 0.5 percent final tax on turnover up to about US$300,000 a year (Rp4.8 billion); excludes content creators | Small sellers in every channel | Primary text read |
| Platform data to BPS (BPS Regulation 4/2023) | E-commerce operators must send BPS their revenue, transactions and numbers of sellers and buyers, with sanctions | BPS's coverage | Primary text read |
| Economic census 2026 | Door-to-door count of all businesses, including online selling, affiliates and influencers | BPS's sampling frame | News reports; results not yet released |
| Ban on payments on social media (Trade Minister Regulation 31/2023, carried into Regulation 19/2026) | Bars social media platforms from handling payments for sales | Where online sales are paid | Primary text read |

Table F1 shows that most of the rules act on three parts of the statistics, the take rate, the sellers inside marketplaces and the coverage of BPS's survey, and that two reach small sellers in every channel and where online sales are paid.
