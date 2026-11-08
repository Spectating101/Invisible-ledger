# Appendices

These appendices hold the detail that the main text points to. Nothing here changes a result in Chapter 5.

## Appendix A. Definition of variables

**Table A1. Definition of variables**

This table lists every variable and symbol used in the empirical analyses, with its definition and data source. BPS is Badan Pusat Statistik, Statistics Indonesia; GDP is gross domestic product; SEC is the US Securities and Exchange Commission; ROA is return on assets; CCI is the consumer confidence index. Form 20-F is the annual report that foreign companies listed in the United States file with the SEC. The subscripts i and t mark the platform and the year. Amounts in the text are in US dollars, at the World Bank's average rate for the year (World Bank 2026). Growth is the simple percentage change, g(X), defined in Panel A.

| Variable | Definition | Source |
|---|---|---|
| *Panel A: Platform measures* | | |
| TransValue | Transaction value (V~it~): everything bought through platform i in year t, in the company’s own currency. Companies also call it gross merchandise value (GMV), gross transaction value (GTV), total payments volume or total processing value (TPV). Tables 5.2 and B3 report it in US$ million, converted at the World Bank's average rate for the year. lnTransValue is its natural logarithm, with the amount in US$ million (Table 5.3). | Company annual reports, annual filings (Form 20-F) and investor releases; Appendix B lists each series |
| Revenue | Revenue (R~it~): what the platform recognizes as its own income in its accounts, for the same business and period as TransValue. Tables 5.2 and B3 report it in US$ million, converted as for TransValue. | Company annual reports, annual filings (Form 20-F) and investor releases |
| TakeRate | Take rate (m~it~): Revenue divided by TransValue, the share of each sale that the platform keeps, expressed as a fraction; in Table 5.2 it is winsorized together with EcoRatio (one divided by one plus the winsorized EcoRatio). | Company reports |
| FeeRate | Fee rate (f~it~): the platform’s revenue before customer incentives, divided by TransValue. | Company reports |
| IncentiveRate | Incentive rate (s~it~): customer incentives divided by TransValue. Customer incentives are the discounts, vouchers and other promotions that a platform pays for, which accounting rules normally deduct from revenue. Blibli’s incentives are a proxy: its gross profit before discount, which Blibli defines as gross profit after adding back discounts and subsidies, less its net revenue. The proxy also contains the direct costs of third-party revenue, so it overstates Blibli’s incentives. | Company reports |
| Wedge | Invisible wedge (W~it~): TransValue minus Revenue, the part of transaction value that lies outside revenue, in currency. lnWedge is its natural logarithm, with the amount in US$ million. | Company reports |
| EcoRatio | Ecosystem ratio (E~it~): Wedge divided by Revenue, equal to one divided by TakeRate, minus one. The author’s own measure. lnEcoRatio is its natural logarithm, used in a check in Table C2. | Company reports |
| Growth | Growth of X from one year to the next as a share of the first year (g(X~t~)): (X~t~ − X~t−1~) divided by X~t−1~. A value of 0.09 means 9 percent. | Company reports; BPS (2025a, 2025b); London Stock Exchange Group (LSEG) data |
| GrowthDivergence | Growth divergence (D~it~): the growth of Revenue minus the growth of TransValue. A value of 0.62 means 62 percentage points. | Company reports |
| *Panel B: National and survey measures* | | |
| SellerCount | Count of online sellers: BPS’s estimate of the number of businesses selling online in year t (N~t~). | BPS-Statistics Indonesia (2025a, 2025b); BPS e-commerce survey files of the 2021, 2023 and 2024 rounds (licensed) |
| OnlineSales | Total online sales value: BPS’s published value of online sales in year t (Y~t~). | BPS-Statistics Indonesia (2025a, 2025b) |
| SalesPerBusiness | Sales per business: OnlineSales divided by SellerCount (Y~t~ / N~t~). | BPS (2025a, 2025b) |
| OnlineSalesGrowth | Growth of OnlineSales from year t − 1 to year t, as a simple percentage change (equation (9)). | BPS (2025a, 2025b) |
| SellerCountGrowth | Growth of SellerCount from year t − 1 to year t, as a simple percentage change; the extensive margin of equation (9). | BPS (2025a, 2025b) |
| SalesPerBusinessGrowth | Growth of SalesPerBusiness from year t − 1 to year t, as a simple percentage change; the intensive margin of equation (9). | BPS (2025a, 2025b) |
| CountLead | SellerCountGrowth less SalesPerBusinessGrowth, in percentage points; H2 holds when it is positive (Table 5.7). | BPS (2025a, 2025b) |
| First-time entry | A seller that reports beginning to sell online in the year being measured. The entry test uses the share of such sellers among the sellers of 2023. | BPS e-commerce survey file of the 2024 round (licensed) |
| CountGrowth | Growth of the weighted count of online sellers in a province between the 2023 file (activity year 2022) and the 2024 file (activity year 2023). | BPS e-commerce survey files for 2023 and 2024 (licensed) |
| EntryCeiling | The growth in a province’s count that first-time entry alone could produce: the share of sellers who began in 2023, divided by one less that share. | BPS e-commerce survey files for 2023 and 2024 (licensed) |
| Growth entry cannot explain | CountGrowth minus EntryCeiling: the part of a province’s growth in the count that first-time entry cannot produce (Table 5.8). | BPS e-commerce survey files for 2023 and 2024 (licensed) |
| SampleGrowth | Growth in the number of survey rows in a province between the two files. | BPS e-commerce survey files for 2023 and 2024 (licensed) |
| lnCount2022 | Natural logarithm of the province’s weighted count of online sellers for 2022. | BPS e-commerce survey files for 2023 and 2024 (licensed) |
| SalesGrowth20to22 | Growth of a province's online sales between activity year 2020 (file of 2021) and activity year 2022 (file of 2023): the natural logarithm of its online sales in 2022 less that in 2020, with sales built from revenue brackets (Table C9). | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| CountGrowth20to22 | Growth of the weighted count of online sellers in a province between activity years 2020 and 2022, as the difference in natural logarithms. | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| SampleGrowth20to22 | Growth in the number of survey rows in a province between the two files, as the difference in natural logarithms. | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| lnCount2020 | Natural logarithm of the province's weighted count of online sellers for 2020. | BPS e-commerce survey files for 2021 and 2023 (licensed) |
| *Panel C: Market variables* | | |
| MarketValue | Market value (MV~it~): the year-end market value of listed platform i. | London Stock Exchange Group (LSEG) data (licensed) |
| MarketValueGrowth | Growth of market value (g(MV~it~)), the simple percentage change from the previous year, as defined for Growth in Panel A. | LSEG data (licensed) |
| TakeRateGrowth | Growth of the take rate (g(m~it~)), the simple percentage change from the previous year, as defined for Growth in Panel A. | Company reports |
| *Panel D: Variables of the regressions* | | |
| EcoRatio (winsorized) | EcoRatio, set to its 5th percentile below that value and to its 95th percentile above that value, across all platform-years. | Company reports |
| Gap | The ratio of the median size of the yearly take-rate change of the Indonesian and regional platforms to that of the foreign platforms (Panel B of Table 5.4), where the size is the absolute simple percentage change in TakeRate. In the regression rows, the exponential of the coefficient on IndonesiaRegion in a regression of the natural logarithm of each platform's median size. | Company reports |
| TakeRateShare | The take rate's share of a revenue move: the absolute GrowthDivergence divided by the sum of the absolute growth of TransValue and the absolute GrowthDivergence, for a pair of consecutive years, with growth as the simple percentage change (Appendix B.2). | Company reports |
| RevenueGrowth | Growth of revenue (g(R~it~)) as defined in Panel A, for consecutive years of one platform only, set to the 5th and 95th percentiles across all platforms. | Company reports |
| TransValueGrowth | Growth of transaction value (g(V~it~)) as defined in Panel A, for consecutive years of one platform only, set to the 5th and 95th percentiles across all platforms. | Company reports |
| Assets | The company's total assets in US$ million, converted at the period-average official exchange rate of the reporting currency. lnAssets is its natural logarithm. For the Indonesian platforms of Table 5.6 and Table C5, the amount is that of the company group: GoTo for Tokopedia, GoTo on-demand and GoPay; Sea for Shopee; Grab for Grab Deliveries and Grab Mobility. | Annual filings with the U.S. Securities and Exchange Commission (SEC) (U.S. Securities and Exchange Commission 2026); published financial statements; World Bank (2026) |
| ROA | Return on assets: total net income (loss) for the year, including the share of non-controlling interests, divided by total assets, at the level of the company group, as for lnAssets. In Tables 5.2 to 5.5 it is set to its 5th percentile below that value and to its 95th percentile above that value, across all platform-years. | Company annual reports and audited financial statements |
| DebtRatio | Total liabilities divided by total assets, at the level of the company group, as for lnAssets. In Tables 5.2 to 5.5 it is winsorized in the same way as ROA. | Company annual reports and audited financial statements |
| Controls | A row of Table 5.4 that marks whether lnYearsListed, lnAssets, platform type, ROA and DebtRatio are included in the column (Yes) or not (No). | Own tabulation |
| Home-market variables | A row of Table 5.5 that marks whether GDPGrowth, Inflation, HouseholdGrowth and PolicyRate of the platform's main market are included in the column (Yes) or not (No). | Own tabulation |
| YearsListed | The number of years since the platform's first public offering of shares on a stock exchange, through an initial public offering or first trading after a merger with a listed acquisition company; zero before listing. lnYearsListed is ln(1 + YearsListed). | Company prospectuses, annual reports and filings with the SEC, and stock-exchange notices (Table B1) |
| IndonesiaRegion | A dummy variable that equals one for Tokopedia, Blibli, Bukalapak and the on-demand businesses of Grab and GoTo, and zero for the 27 foreign platforms. Regional means that Grab's series covers Southeast Asia and GoTo's on-demand series includes Vietnam to 2024, not regions of Indonesia. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| EmergingMarket | A dummy variable that equals one if the platform's main market is an emerging economy (Argentina, Brazil, China, India, Indonesia, Kazakhstan, Nigeria, Russia or Turkey) and zero otherwise; used in a check in Table C2. | Author's classification of the main market in Table B1, from each company's annual report (Appendix B) |
| Median take-rate change | The median, over a platform's pairs of consecutive years, of the size of the yearly simple percentage change in its take rate; one number per platform (Table B1 and Panel B of Table 5.4). | Company reports |
| OnDemand | A dummy variable that equals one if the platform is an on-demand platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Travel | A dummy variable that equals one if the platform is a travel platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Freelance | A dummy variable that equals one if the platform is a freelance platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| Resale | A dummy variable that equals one if the platform is a resale platform and zero otherwise. The base category is marketplace. | Author's classification from each company's description of its business and markets in its annual report (Appendix B) |
| GDPGrowth | Growth of real gross domestic product of the platform’s main market in year t, in percent. In the Indonesian analysis it is Indonesia’s. | World Bank (2026) |
| Inflation | Growth of consumer prices of the platform’s main market in year t, in percent. In the Indonesian analysis it is Indonesia’s inflation in December, year on year. | World Bank (2026); BPS-Statistics Indonesia for the Indonesian analysis |
| HouseholdGrowth | Growth of real household final consumption expenditure of the platform’s main market in year t, in percent. | World Bank (2026) |
| PolicyRate | The central bank’s policy rate in the platform’s main market, mean of the monthly values in year t, in percent. The euro-area rate is used for Germany. | Bank for International Settlements (2026) |
| *Panel E: Variables of the Indonesian-platform analysis (Table 5.6, Table C5 and Appendix B)* | | |
| Age | The year less the year the platform was founded: Tokopedia 2009, Gojek 2010 (for GoTo on-demand), Bukalapak 2010, Blibli 2011, Grab 2012, Shopee 2015, GoPay 2016. | Company websites and prospectuses |
| Unemployment | The open unemployment rate in August, in percent. | BPS-Statistics Indonesia |
| CCI | The consumer confidence index of Bank Indonesia’s December survey; values above 100 indicate optimism. | Bank Indonesia |
| lnEcomGMV | The natural logarithm of Indonesia’s e-commerce gross merchandise value in US$ billion, as estimated in each year’s e-Conomy SEA report. GMV, gross merchandise value, is the report’s name for transaction value. | Google, Temasek and Bain & Company (2024) |

The captions of the main tables state each table's purpose, its variables and its sample. The details that belong with them are these.

Table 5.1. Wedges and ratios are calculated from unrounded values, so rounded amounts may not add.

Table 5.2. The Indonesian and regional platforms are marketplaces and on-demand businesses, so no platform of the group is of type Travel, Freelance or Resale, and those rows show a dash for it. ROA and DebtRatio are fractions. The means of the dummy variables are the shares of platform-years of each type. Some values are missing for the first year of a platform, for 2025, and for the policy rate of Kazakhstan and Nigeria.

Tables 5.4 to 5.6. R² is the share of the variation in the dependent variable that the model explains, and adjusted R² corrects it for the number of regressors.

Table 5.4. In the regression rows of Panel B, Gap is the exponential of the coefficient on IndonesiaRegion. The main test of Panel B compares median yearly take-rate changes of 22.4 percent at the Indonesian and regional platforms and 6.2 percent abroad. Sea (Shopee), whose series also covers Taiwan and Brazil, is foreign; as its take rate moves like the Indonesian and regional ones, this works against finding a gap, and one row moves it. The last five rows of Panel B drop Ozon, and the last four regress the natural logarithm of each platform's median take-rate change on IndonesiaRegion and the stated controls. The median take-rate changes in Panel B are fractions. The all-except-on-demand row and the four regression rows use every pair of consecutive years in the panel, without the scope rule applied to the eight platforms chosen first, so their medians differ slightly from those of Table B1. The stars in the median rows of Panel B are two-sided exact permutation p-values: every assignment of the group label is listed, and the p-value is twice the smaller of the two tail shares of the difference in group medians (the share of assignments whose difference is at least as large as the observed one, and the share whose difference is at most as large). The Indonesian and regional medians lie at the top of the distribution, so the upper tail is the smaller one and the two-sided value is twice the one-sided one; the regression rows use a two-sided p-value from 9,999 random permutations of the residuals of the model without the group dummy; the last row adds each platform's median ROA and DebtRatio and uses the 29 platforms that have both. The Mann–Whitney and shuffle p-values in Table C1 are one-sided.

Table 5.6. TakeRate, ROA and DebtRatio are fractions. Panels B and C are two views of one variable. EcoRatio is not winsorized here, and winsorizing it at its 5th and 95th percentiles moves the coefficient on Age in column (1) of Panel B only from −9.038 to −8.407 (p = 0.007 in both). The bootstrap clusters by platform, but the six platforms include three in one company group.

Table 5.5. The take rate and its parts are not regressors, because EcoRatio equals one divided by the take rate, minus one. The wild cluster bootstrap uses 2,999 replications.

Table 5.7. BPS published two counts for 2023, 3,816,750 businesses, used throughout, and 3,934,981 in another of its releases; the 2023 to 2024 rows use each. In Panel B, the sellers with an earlier start year who were newly counted in 2023, and their sales, are taken out of the 2023 statistics before the split of 2022 to 2023 is repeated, first assuming that no seller stopped and then that sellers stopped at about 5 percent a year; each range covers the readings of BPS's sales brackets.

Table 5.8. The dependent variable is the count and not sales, because the 2024 file has no sales amounts by province. Each province enters once, so the errors are not clustered.

## Appendix B. Platforms, samples and windows

The thesis uses six samples, and each count has one meaning. The panel of 213 platform-years of 32 platforms (20 Indonesian and regional, 193 foreign) is the sample of Tables 5.2, 5.3 and 5.5; in Table 5.5, 193 platform-years have total assets, return on assets and debt, and 170 also have the market controls. The growth tests of Table 5.4 use the 181 pairs of consecutive years in it (15 Indonesian and regional, 166 foreign), and columns (4) to (6) the 15, 157 and 172 with both statements; the slope regression uses 31 of the 32 platforms, because the one pair of years of Ozon starts in a year that fails the own-goods rule for the added platforms. The Indonesian panel, 22 platform-years of six platforms, is the sample of Table 5.6 and column (1) of Table C5; the other columns of Table C5 vary it, with 24, 15 and 34 platform-years (Table C5). Table 5.8 has 34 provinces, which are provinces and not platforms.

### B.1 The 32 platforms

Each foreign series covers the whole company, except the commerce segments of Mercado Libre and Sea (Shopee) and Rakuten's domestic e-commerce segment, so its coverage is every market in which that business sells. A series spans the years for which both transaction value and revenue were collected from the company's filings, and a missing year is never filled in, so a series can give fewer pairs than its span of years. The main market is the country whose macroeconomic conditions are attached to a platform: the United States for most US-listed platforms, Indonesia for Sea (Shopee), Nigeria for Jumia, Brazil for Mercado Libre and Argentina for Despegar. The listing year is the year of the platform's first public offering of shares, through an initial public offering or first trading after a merger with a listed acquisition company, checked against each company's prospectus, filings or the exchange's notice. Expedia is dated from its listing after its 2005 spin-off from IAC. Kaspi.kz is dated from its 2020 offering in London, although its shares had traded on the Kazakhstan Stock Exchange since 2018. Dating it from 2018 changes the coefficient on IndonesiaRegion in column (4) of Table 5.5 from 12.403 to 12.300 and on lnYearsListed from −2.026 to −2.209, and leaves column (6) of Table 5.4 unchanged. A pair is two consecutive years that pass two rules: for the platforms added, the later year is not one in which own goods exceed half of revenue, and a pair used for a growth rate also needs the earlier year to pass; for the eight chosen first, the reporting scope did not change. Ozon's one pair passes for the take-rate comparison but starts in a year that fails the own-goods rule, so it gives no growth rate (Appendix C). GoTo on-demand's pairs run across its exit from Vietnam in 2024; Table C1 gives the test without GoTo on-demand. Left out after examination: Dingdong, JD.com, Jumei, Liquidity Services, Newegg and Vipshop, because their own goods are most of revenue in every year; and four platforms that disclose no transaction value (Nebius Group, formerly Yandex; Trip.com; Tuniu; and Uxin).

**Table B1. The 32 platforms**

This table lists the 32 platforms of the panel behind the growth tests of Section 5.2 and Table 5.5 (Table 5.5 uses up to 30 of them, because no return on assets or debt is available for Rakuten and Zalando, and 28 in the columns with market variables): the five Indonesian and regional series and the 27 foreign platforms, eight chosen first and 19 added. For each it gives the type, the main market, the geographic coverage of its series, the first and last year of the series as the comparison of take-rate moves uses it, which for some platforms differs from the panel years of Tables 5.2 and 5.5, the number of yearly pairs it contributes to the comparison of take-rate moves, the platform's median size of the yearly change in the take rate (median take-rate change), as a simple percentage change expressed as a fraction (0.100 is a change of 10 percent up or down), and the year it listed on a stock exchange. Main markets are country codes: Argentina (AR), Brazil (BR), China (CN), Germany (DE), Indonesia (ID), India (IN), Japan (JP), Kazakhstan (KZ), Nigeria (NG), Russia (RU), Turkey (TR) and the United States (US). The type and the main market are the author's classification from each company's description of its business in its annual report. Years are fiscal years; Mogu and Yatra close their year in March. Amounts are converted to US dollars from each company's reporting currency. PT stands for Perseroan Terbatas, an Indonesian limited company. Data are from each company's annual reports, filings and results releases: Tokopedia and GoTo on-demand (GoTo Gojek Tokopedia 2023, 2024b, 2025, 2026a, 2026b), Blibli (PT Global Digital Niaga Tbk 2022, 2023a, 2023b, 2025a, 2025b, 2026a, 2026b), Bukalapak (PT Bukalapak.com Tbk 2022a, 2022b, 2023, 2024, 2025), Grab (Grab Holdings Limited 2021, 2022–2026), Etsy (Etsy, Inc. 2019–2026), Jumia (Jumia Technologies AG 2020–2026), Mercado Libre (MercadoLibre, Inc. 2016–2026), Rakuten (Rakuten Group, Inc. n.d., 2026), Sea (Sea Limited 2018–2026), Shopify (Shopify Inc. 2017–2026), Zalando (Zalando SE n.d., 2023, 2024, 2025, 2026), eBay (eBay Inc. 2019–2026), ACV Auctions (ACV Auctions Inc. 2022–2026), Waitr (Waitr Holdings Inc. 2019–2023), Alibaba (Alibaba Group Holding Limited 2015–2026), Despegar (Despegar.com, Corp. 2018–2025), 1stDibs (1stdibs.com, Inc. 2022–2026), Expedia (Expedia Group, Inc. 2015–2026), Fiverr (Fiverr International Ltd. 2020–2026), Grubhub (GrubHub Inc. 2015–2021), Hepsiburada (D-Market Electronic Services & Trading 2022–2026), Kaspi.kz (Joint Stock Company Kaspi.kz 2024–2026), Mogu (MOGU Inc. 2019–2026), Ozon (Ozon Holdings PLC 2021–2023), PDD Holdings (PDD Holdings Inc. 2019–2026), RB Global (RB Global, Inc. 2016–2026), The RealReal (TheRealReal, Inc. 2020–2026), Vivid Seats (Vivid Seats Inc. 2022–2026), Upwork (Upwork Inc. 2019–2026), Vacasa (Vacasa, Inc. 2022–2025) and Yatra (Yatra Online, Inc. 2017–2026).

| Platform | Group | Type | Main market | Geographic coverage | Years | Pairs | Median take-rate change | Listed |
|---|---|---|---|---|---|---:|---:|---:|
| Tokopedia | Indonesian and regional | Marketplace | ID | Indonesia: GoTo's e-commerce segment, run by PT Tokopedia (GoTo Gojek Tokopedia 2024b) | 2022–2023 | 1 | 0.682 | 2022 |
| Blibli | Indonesian and regional | Marketplace | ID | Indonesia: third-party retail segment, including online travel | 2021–2025 | 4 | 0.224 | 2022 |
| Bukalapak | Indonesian and regional | Marketplace | ID | Indonesia, mainly: the whole group, including Mitra | 2020–2023 | 3 | 0.147 | 2021 |
| Grab on-demand | Indonesian and regional | On-demand | ID | Southeast Asia: rides and deliveries | 2020–2024 | 4 | 0.237 | 2021 |
| GoTo on-demand | Indonesian and regional | On-demand | ID | Indonesia, and Vietnam to 2024; 2022 transaction value estimated | 2022–2025 | 3 | 0.099 | 2022 |
| Etsy | Foreign, chosen first | Marketplace | US | Worldwide | 2019–2024 | 3 | 0.068 | 2015 |
| Jumia | Foreign, chosen first | Marketplace | NG | Africa | 2021–2025 | 3 | 0.174 | 2019 |
| Mercado Libre | Foreign, chosen first | Marketplace | BR | Latin America | 2021–2023 | 2 | 0.060 | 2007 |
| Rakuten | Foreign, chosen first | Marketplace | JP | Japan | 2024–2025 | 1 | 0.018 | 2000 |
| Sea / Shopee | Foreign, chosen first | Marketplace | ID | Southeast Asia, Taiwan and Brazil | 2017–2025 | 7 | 0.290 | 2017 |
| Shopify | Foreign, chosen first | Marketplace | US | Worldwide | 2019–2025 | 5 | 0.052 | 2015 |
| Zalando | Foreign, chosen first | Marketplace | DE | Europe | 2020–2024 | 4 | 0.020 | 2014 |
| eBay | Foreign, chosen first | Marketplace | US | Worldwide | 2021–2025 | 4 | 0.028 | 1998 |
| ACV Auctions | Foreign, added | Resale and auctions | US | United States | 2020–2025 | 5 | 0.168 | 2021 |
| Waitr | Foreign, added | On-demand | US | United States | 2016–2022 | 6 | 0.107 | 2018 |
| Alibaba | Foreign, added | Marketplace | CN | China | 2014–2021 | 7 | 0.236 | 2014 |
| Despegar | Foreign, added | Travel and ticketing | AR | Latin America | 2015–2024 | 9 | 0.067 | 2017 |
| 1stDibs | Foreign, added | Resale and auctions | US | Worldwide | 2019–2025 | 6 | 0.033 | 2021 |
| Expedia | Foreign, added | Travel and ticketing | US | Worldwide | 2014–2025 | 11 | 0.034 | 2005 |
| Fiverr | Foreign, added | Freelance | US | Worldwide | 2018–2025 | 7 | 0.056 | 2019 |
| Grubhub | Foreign, added | On-demand | US | United States | 2014–2020 | 6 | 0.090 | 2014 |
| Hepsiburada | Foreign, added | Marketplace | TR | Turkey | 2019–2024 | 5 | 0.033 | 2021 |
| Kaspi.kz | Foreign, added | Marketplace | KZ | Kazakhstan | 2021–2025 | 4 | 0.078 | 2020 |
| Mogu | Foreign, added | Marketplace | CN | China | 2017–2026 | 9 | 0.206 | 2018 |
| Ozon | Foreign, added | Marketplace | RU | Russia | 2021–2022 | 1 | 0.162 | 2020 |
| PDD Holdings | Foreign, added | Marketplace | CN | China | 2017–2021 | 4 | 0.135 | 2018 |
| RB Global | Foreign, added | Resale and auctions | US | Worldwide | 2014–2025 | 11 | 0.062 | 1998 |
| The RealReal | Foreign, added | Resale and auctions | US | United States | 2017–2025 | 8 | 0.040 | 2019 |
| Vivid Seats | Foreign, added | Travel and ticketing | US | United States and Canada | 2019–2025 | 6 | 0.077 | 2021 |
| Upwork | Foreign, added | Freelance | US | Worldwide | 2017–2025 | 8 | 0.035 | 2018 |
| Vacasa | Foreign, added | Travel and ticketing | US | North and Central America | 2019–2024 | 5 | 0.034 | 2021 |
| Yatra | Foreign, added | Travel and ticketing | IN | India | 2015–2026 | 11 | 0.034 | 2016 |

Table B1 shows that every Indonesian and regional platform moved its take rate by more than the foreign median of 0.062 in a typical year.

In Table B1, 19 of the 27 foreign platforms moved their take rate by 10 percent or less in a typical year, and the median foreign platform by 0.062. The eight that moved more include Sea (0.290), Alibaba (0.236) and Mogu (0.206). GoTo on-demand moved least, by 0.099, and Tokopedia's one pair, 0.682, is the largest move in Table B1.

### B.2 The seven windows traced

The take rate's share of a revenue move is the absolute growth divergence D divided by the sum of the absolute growth of transaction value and the absolute D, taken for each pair of consecutive years, with growth as the simple percentage change. Revenue growth equals transaction value growth plus D exactly, so the two parts add up. The same split for the wedge uses the growth of the wedge, which is transaction value times one less the take rate. The medians are 71 percent for the eight pairs of Tokopedia, Blibli and Bukalapak and 30 percent for the 29 pairs of the eight foreign platforms chosen first, and for the wedge 5 percent in both groups. A share of the absolute changes is not a share of net growth. The three-part split of a window below is exact only in logs. For a window from year 0 to year 1, ln(R~1~/R~0~) = ln(V~1~/V~0~) + ln(m~1~/m~0~), so the first term is more commerce and the second the change in the take rate. Because m = f − s (equation (5)), the take-rate part splits into a fee part, (f~1~ − f~0~)/m̄, and an incentive part, −(s~1~ − s~0~)/m̄, where m̄ = (m~1~ − m~0~)/ln(m~1~/m~0~) is the logarithmic mean of the two take rates, so the three parts add up exactly. The split is descriptive.

Seven windows qualify, because the company disclosed both its gross fees and its incentives, or for Blibli the proxy of Table A1: Grab on-demand 2021–24 and 2022–24, GoTo on-demand 2022–25 and 2023–25, Tokopedia 2022–23, and Blibli third-party retail 2022–23 and 2022–25. The windows of one platform overlap, so they are not seven independent cases, and GoTo's windows run across a change in January 2024 from an agency to a principal model for part of its delivery business and across its exit from Vietnam. Data are from the companies' annual reports and results releases.

### B.3 The Indonesian sample by platform

**Table B2. The Indonesian sample by platform**

This table summarizes the 22 platform-years of Table 5.6 and column (1) of Table C5 by platform: the years, the number of platform-years (N), what the data are, and the average transaction value, revenue, take rate and ecosystem ratio. Company-reported rows are data for an Indonesian business; company-segment rows are a company segment aligned with Indonesia (Bukalapak's group, Blibli's third-party retail including tiket.com, and GoPay's financial-technology segment, whose revenue includes lending); estimated rows are Shopee's Indonesian business, Sea's regional data times an Indonesian share estimated by Momentum Works. Amounts are in millions of United States dollars (US$ million) at the World Bank's average rate for the year. Data are from company annual reports, audited statements and results releases. Appendix A provides variable definitions in greater detail. Sources: GoTo Gojek Tokopedia (2023, 2024b, 2025, 2026a, 2026b) for Tokopedia, GoTo on-demand and GoPay; PT Bukalapak.com Tbk (2022a, 2022b, 2023, 2024, 2025); PT Global Digital Niaga Tbk (2022, 2023a, 2023b, 2025a, 2025b, 2026a, 2026b) for Blibli; Sea Limited (2018–2026) for Shopee, estimated as described in Section 4.3.

| Platform | Years | N | Data | TransValue (US$ million) | Revenue (US$ million) | TakeRate | EcoRatio |
|---|---|---:|---|---:|---:|---:|---:|
| Blibli | 2021–2025 | 5 | Company segment | 2,704 | 55 | 0.018 | 85.615 |
| Bukalapak | 2020–2023 | 4 | Company segment | 8,886 | 190 | 0.020 | 51.018 |
| GoPay | 2024–2025 | 2 | Company segment | 35,612 | 288 | 0.008 | 125.574 |
| GoTo (on-demand) | 2024–2025 | 2 | Company-reported | 3,970 | 725 | 0.183 | 4.484 |
| Shopee | 2019–2025 | 7 | Estimated | 19,875 | 2,067 | 0.094 | 11.032 |
| Tokopedia | 2022–2023 | 2 | Company-reported | 17,363 | 338 | 0.020 | 53.029 |
| All platforms, mean | 2019–2025 | 22 | | 13,731 | 828 | 0.057 | 48.888 |

Table B2 shows that the take rates of the six Indonesian platforms range from 0.008 at GoPay to 0.183 at GoTo on-demand.

### B.4 The Indonesian samples in annual form

This section describes the sample of Table 5.6: 22 platform-years of the Indonesian platforms and of Shopee's Indonesian business, between 2019 and 2025. Fifteen are company data for an Indonesian business or segment, and Shopee's seven are estimated at an Indonesian share (Table B2). GoTo's on-demand data for 2022 and 2023, which include Vietnam, are excluded; column (2) of Table C5 includes them, with the inputs as first collected. Figure B1 shows the 22 platform-years by year, with Shopee's estimated rows marked. GoPay's two rows are the payment volume and revenue of GoTo's financial-technology segment, whose revenue includes lending. Without them, column (1) of Table 5.6 gives coefficients on Age of −0.094 for lnWedge, −5.982 for EcoRatio and 0.013 for TakeRate, against −0.154, −9.038 and 0.014 with them; the wild bootstrap p-values for Age rise, to 0.415, 0.372 and 0.338, with five platforms.

![Figure B1](figures/figB1_indonesia_sample_v2.png)

**Figure B1. The Indonesian sample of Table 5.6 by year.** This figure shows how the 22 platform-years of Table 5.6 are spread over time and how far the take rates of the six platforms differ. Panel A shows the aggregate transaction value of the platforms in the sample in each year, in US$ billion, with the number of platform-years (N) in parentheses; the hatched part is Shopee's estimated Indonesian transaction value. Panel B shows the take rate of each platform on a log scale, so that equal distances are equal percentage changes; Shopee's line is dashed because it is estimated, and its take rate equals Sea's regional one. The make-up of the sample changes over time: Tokopedia's segment data end in 2023, GoTo's on-demand business enters in 2024, after the years that include Vietnam, and GoPay also enters in 2024.  The aggregate in Panel A adds reported measures that can overlap, since payments through GoPay can include purchases on Tokopedia or Gojek, so it shows the make-up of the sample and not total commerce. Data are from company annual reports, results releases and filings, and from Momentum Works (2024) for Shopee's Indonesian share.

**Table B3. Summary statistics, Indonesian sample**

This table reports summary statistics for the 22 platform-years of Table 5.6: the number of observations (N), the mean, the standard deviation (Std. dev.), the minimum, the median (P50) and the maximum. Panel A gives the platform variables, including the return on assets (ROA); TransValue and Revenue are in millions of United States dollars (US$ million), lnWedge and lnAssets are natural logarithms of amounts in US$ million, and TakeRate, ROA and DebtRatio are fractions. Panel B gives the Indonesian market variables: GDPGrowth, Inflation and Unemployment in percent, the consumer confidence index (CCI) in index points, and lnEcomGMV, the natural logarithm of the e-Conomy estimate in US$ billion. Appendix A provides variable definitions in greater detail. Data are from company annual reports, results releases and filings, BPS, Bank Indonesia, the World Bank and Google, Temasek and Bain.

*Panel A. Platform variables*

| Variables | N | Mean | Std. dev. | Min | P50 | Max |
|---|---:|---:|---:|---:|---:|---:|
| TransValue | 22 | 13,731 | 11,057 | 1,100 | 10,571 | 40,030 |
| Revenue | 22 | 828 | 1,125 | 9 | 313 | 4,057 |
| TakeRate | 22 | 0.057 | 0.057 | 0.005 | 0.026 | 0.189 |
| EcoRatio | 22 | 48.888 | 49.990 | 4.282 | 37.103 | 185.181 |
| lnWedge | 22 | 9.081 | 0.975 | 6.996 | 9.240 | 10.589 |
| Age | 22 | 10.364 | 3.110 | 4.000 | 10.500 | 15.000 |
| lnAssets | 22 | 8.132 | 1.319 | 5.181 | 7.920 | 10.288 |
| ROA | 22 | −0.207 | 0.358 | −1.673 | −0.126 | 0.072 |
| DebtRatio | 22 | 0.403 | 0.213 | 0.030 | 0.385 | 0.776 |

*Table B3 (continued). Panel B. Indonesian market variables*

| Variables | N | Mean | Std. dev. | Min | P50 | Max |
|---|---:|---:|---:|---:|---:|---:|
| GDPGrowth | 22 | 4.270 | 2.114 | −2.070 | 5.050 | 5.310 |
| Inflation | 22 | 2.823 | 1.393 | 1.570 | 2.610 | 5.510 |
| Unemployment | 22 | 5.575 | 0.741 | 4.850 | 5.320 | 7.070 |
| CCI | 22 | 120.632 | 8.421 | 96.500 | 123.500 | 127.700 |
| lnEcomGMV | 22 | 4.021 | 0.306 | 3.045 | 4.127 | 4.263 |

Table B3 shows that the take rate averages 0.057 with a standard deviation of 0.057, and that the platforms are on average about ten years old.

## Appendix C. The checks on the tests of Hypothesis 1 and on the regressions

### C.1 The checks

**Table C1. Checks on the test of the size of take-rate moves**

This table repeats the main test of Section 5.2 (Panel B of Table 5.4) under other samples and measures. Each row uses the measure of Section 5.2, the size of the yearly simple percentage change in the take rate, with one median per platform, unless the row names another measure: the two rows after the main test use the change in the log take rate and the change over the mean of the two take rates, and the rows in points use growth divergence, the measure of the narrower earlier test. Each row gives the median for the Indonesian and regional group and for the foreign group, and the one-sided Mann–Whitney and shuffle p-values where both exist. The first row is the main test. The two rows on how platforms book shopper discounts use a different random draw for the shuffle. The marketplaces-only and all-except-on-demand rows use every pair of consecutive years in the panel, without the scope rule applied to the eight platforms chosen first. The analysis is exploratory except for the quarterly row, whose prediction was registered in logs (Table D1). Data are from company annual reports, filings and results releases. Appendix A provides variable definitions in greater detail. A blank cell means that the statistic was not computed for that row.

| Check | Indonesian and regional (median) | Foreign (median) | Mann–Whitney p | Shuffle p |
|---|---:|---:|---:|---:|
| Main test, 5 against 27 | 0.224 | 0.062 | 0.003 | 0.009 |
| Main test with the absolute change in the log take rate, the first measure | 0.201 | 0.062 | 0.004 | 0.018 |
| Main test with the absolute change over the mean of the two take rates | 0.199 | 0.062 | 0.004 | 0.021 |
| 5 against the 8 chosen first | 0.224 | 0.056 | 0.023 | 0.035 |
| 5 against the 19 added | 0.224 | 0.067 | 0.004 | 0.007 |
| Without the 8 foreign platforms that book shopper discounts as marketing costs (exploratory) | 0.224 | 0.062 | 0.004 | 0.006 |
| Only the 11 foreign platforms that deduct shopper discounts from revenue (exploratory) | 0.224 | 0.077 | 0.004 | 0.005 |
| Growth divergence in points, 5 against 26 | 26.981 | 6.471 | 0.005 | |
| Without Ozon, 26 foreign platforms | 0.224 | 0.061 | 0.002 | 0.010 |
| Without Zalando, 26 foreign platforms | 0.224 | 0.065 | 0.004 | 0.010 |
| Without Ozon and Zalando, 25 foreign platforms | 0.224 | 0.062 | 0.003 | 0.012 |
| Without Blibli third-party retail | 0.192 | 0.062 | 0.009 | 0.025 |
| Without Bukalapak Group | 0.231 | 0.062 | 0.004 | 0.005 |
| Without GoTo on-demand | 0.231 | 0.062 | 0.002 | 0.007 |
| Without Grab on-demand | 0.186 | 0.062 | 0.011 | 0.029 |
| Without Tokopedia | 0.186 | 0.062 | 0.014 | 0.029 |
| Three marketplaces against the 8 chosen first, comparing pairs of years, absolute growth divergence in points | 38.917 | 7.105 | 0.002 | 0.061 |
| Three marketplaces against the 8 chosen first, one median per platform, absolute growth divergence in points | | | 0.024 | |
| Tokopedia and GoTo on-demand as one company, 4 against 27 | 0.231 | 0.062 | 0.002 | 0.005 |
| Marketplaces only, 3 against 13 (the 31 platforms with a growth rate) | 0.224 | 0.076 | 0.029 | 0.098 |
| All platforms except on-demand, 3 against 24 (the 31 platforms with a growth rate) | 0.224 | 0.059 | 0.008 | 0.035 |
| Exact tests over all 201,376 ways to pick the five platforms, main test (exploratory) | 0.224 | 0.062 | 0.003 | 0.010 |
| Sea moved to the regional group, 6 against 26 (exploratory; exact tests) | 0.231 | 0.061 | <0.001 | <0.001 |
| Dropping any two of the five platforms, 10 cases (exploratory; exact test) | 0.147 to 0.237 | 0.062 | 0.002 to 0.050 | |
| Only years up to 5 after listing, 4 against 18 platforms (exploratory; exact test) | 0.186 | 0.069 | 0.049 | |
| Quarterly pairs, 3 against 8 (same quarter a year earlier) | 0.074 | 0.049 | 0.188 | 0.326 |

Table C1 shows that the gap keeps its direction in every check and is significant at the 5% level by the Mann–Whitney test in every check except the quarterly pairs and the weakest way of dropping two platforms (p = 0.050).

The four rows that use exact tests were added after all other results were known, so they are exploratory. Exact tests list every possible assignment of the group labels in each row's sample, and they agree with the approximations in Section 5.2. The typical gap between an Indonesian or regional platform and a foreign one is 0.127 in the size of the yearly simple percentage change in the take rate. That is the median of all 135 pairwise differences, with an exact 95 percent interval of 0.043 to 0.210. The ratio of the group medians is 3.641, and a bootstrap interval of 1.471 to 11.054 shows how loosely five platforms fix its size. Moving Sea to the regional group makes the gap clearer. Dropping two platforms can weaken it. The weakest case drops Tokopedia and Grab, the two largest movers, and leaves p = 0.050. Keeping only the years up to five after listing leaves the same direction, with p = 0.049.

The quarterly sample is Grab on-demand, GoTo on-demand and Blibli against Sea, Airbnb, Booking, DoorDash, eBay, Etsy, Lyft and Uber. Airbnb and Booking use trailing four-quarter sums because they book revenue at check-in. DoorDash pairs ending in 2025Q4 or later are dropped because of an acquisition. The quarterly data come from each company's quarterly results releases (Airbnb, Inc. 2021–2026; Booking Holdings Inc. 2019–2026; DoorDash, Inc. 2021–2026; eBay Inc. 2019–2026; Etsy, Inc. 2019–2026; GoTo Gojek Tokopedia 2022–2026; Grab Holdings Limited 2022–2026; Lyft, Inc. 2020–2026; PT Global Digital Niaga Tbk 2023–2026; Sea Limited 2018–2026; Uber Technologies, Inc. 2019–2026).

In the pairs of the Indonesian and regional group, the take rate changed by 10 percent or less in one third of pairs, against 65 to 69 percent in the foreign groups. The version of the test with growth divergence in points has 26 foreign platforms because Ozon has no pair in which both years pass the own-goods rule. The main test keeps Ozon's pair, whose later year passes, and the first rows above show that dropping it, or Zalando, leaves the result in place.

Foreign platforms did not move their take rates more in their first three years after listing than later: for the 15 foreign platforms with years in both windows, the median size of the yearly change in the log take rate is 0.070 in the first three years and 0.084 later, and a one-sided Wilcoxon test gives p = 0.244 (exploratory).

The comparison in points of the take rate (exploratory, not tabulated) gives a median yearly change of 1.006 points in the Indonesian and regional group and 0.978 points in the foreign group (26 platforms), Mann–Whitney p = 0.652, and a median share kept of 1.589 percent against 16.928 percent.

### C.2 Sampling error and the provinces (exploratory)

Across the 34 provinces, count growth had a rank correlation of 0.096 with the share of new sellers, not statistically significant, and 0.352 with growth in sample size, significant at the 5% level. In 23 provinces count growth exceeded what entry can explain, and these provinces carry 98.5 percent of the increase. The standard error of the national count implied by BPS's published relative standard errors is about 1.4 percent. The 306 thousand sellers that first-time entry does not explain are about 4.6 times the standard error of the change, and 2.3 times if the true error were twice as large.

### C.3 Checks on the growth test and on the regressions (exploratory)

**Table C2. Checks on the coefficient on IndonesiaRegion in Table 5.5**

This table lists the checks on the coefficient on IndonesiaRegion in Table 5.5. Each row gives the coefficient after the stated change, its p-value with standard errors clustered by platform, the wild-bootstrap p-value and the number of observations, where they were computed. All rows use the first specification, without return on assets and DebtRatio (Table C7); the first two rows repeat columns (3) and (6) of Table 5.5 as first estimated. Two rows test regulatory events: one adds a term for Indonesian and regional platform-years from 2023, and one stops the sample in 2022, before the 2023 rules, which leaves 10 of the 20 Indonesian and regional platform-years. Data are from company annual reports and filings, the World Bank and the Bank for International Settlements. Appendix A provides variable definitions in greater detail. A blank cell means that the statistic was not computed for that row.

| Check | Dependent variable | IndonesiaRegion | p, clustered by platform | Wild-bootstrap p | Observations |
|---|---|---:|---:|---:|---:|
| Table 5.5, column (3), first specification | lnWedge | 0.080 | 0.841 | 0.866 | 178 |
| Table 5.5, column (6), first specification | EcoRatio | 17.092 | <0.001 | 0.005 | 178 |
| Without Blibli | lnWedge; EcoRatio | 0.267; 15.330 | | | |
| Without Bukalapak | lnWedge; EcoRatio | -0.256; 16.072 | | | |
| Without GoTo (on-demand) | lnWedge; EcoRatio | 0.148; 18.344 | | | |
| Without Grab (on-demand) | lnWedge; EcoRatio | 0.023; 17.803 | | | |
| Without Tokopedia | lnWedge; EcoRatio | 0.104; 16.620 | | | |
| Without year dummies | lnWedge | -0.302 | 0.395 |  |  |
| Without year dummies | EcoRatio | 12.939 | <0.001 |  |  |
| Without total assets | lnWedge | 1.197 | 0.246 |  | 187 |
| Without total assets | EcoRatio | 17.027 | <0.001 |  | 187 |
| Without years before listing | lnWedge | -0.113 | 0.711 |  | 165 |
| Without years before listing | EcoRatio | 16.244 | <0.001 |  | 165 |
| Without Alibaba, PDD Holdings, Rakuten and Shopify | lnWedge | 0.383 | 0.394 |  |  |
| Without Alibaba, PDD Holdings, Rakuten and Shopify | EcoRatio | 20.954 | <0.001 |  |  |
| With a dummy for emerging home markets | lnWedge | 0.065 | 0.869 | 0.886 |  |
| With a dummy for emerging home markets | EcoRatio | 16.888 | <0.001 | 0.027 |  |
| Without the six platforms with an ambiguous main market (Sea, Jumia, Mercado Libre, Despegar, Shopify, Fiverr) | lnWedge | 0.145 | 0.743 | 0.801 | 144 |
| Without the six platforms with an ambiguous main market (Sea, Jumia, Mercado Libre, Despegar, Shopify, Fiverr) | EcoRatio | 16.974 | <0.001 | 0.024 | 144 |
| With a term for Indonesia from 2023 | lnWedge | 0.083 | 0.883 | 0.916 | 178 |
| With a term for Indonesia from 2023 | EcoRatio | 18.750 | <0.001 | 0.003 | 178 |
| Years up to 2022 only, before the 2023 rules | lnWedge | 0.056 | 0.920 | 0.938 | 124 |
| Years up to 2022 only, before the 2023 rules | EcoRatio | 16.844 | <0.001 | 0.008 | 124 |
| Natural logarithm of the ecosystem ratio | lnEcoRatio | 1.677 | <0.001 | 0.006 |  |
| Ecosystem ratio not winsorized | EcoRatio | 28.550 | 0.008 |  |  |

Table C2 shows that the coefficient on IndonesiaRegion stays large for the ecosystem ratio in every check and is statistically significant in every check for which a p-value was computed, and that it is not statistically significant for the wedge in any.

**Table C3. Checks on the growth slope**

This table gives three checks on the growth slope of Table 5.4. Panel A repeats column (3) of Table 5.4 while adding controls step by step, on the first specification, without ROA and DebtRatio: lnYearsListed and lnAssets, then platform type, then the GDPGrowth, Inflation, HouseholdGrowth and PolicyRate of the platform's main market. Each row gives the number of pairs, the foreign slope, the difference in slope for the Indonesian and regional platforms, its heteroskedasticity-robust standard error and p-value, and the p-value of a wild cluster bootstrap with errors clustered by platform. Panel B gives the Indonesian and regional slope when one platform is dropped. Panel C lists every way of labeling the stated number of platforms as Indonesian and regional and counts the labelings whose gap is at least as large as the observed one; the test is one-sided and stands in for the wild bootstrap, which can fail when so few clusters are treated (MacKinnon and Webb 2018). Growth rates are winsorized at their 5th and 95th percentiles. The analysis is exploratory. Data are from company annual reports and results releases, the World Bank and the Bank for International Settlements. Appendix A provides variable definitions in greater detail.

*Panel A. Controls added step by step*

| Controls added | Year effects | Pairs | Foreign slope | Group difference | Std. error | p, robust | p, wild bootstrap |
|---|---|---:|---:|---:|---:|---:|---:|
| None (Table 5.4, column (3)) | No | 181 | 0.986 | −0.587 | 0.270 | 0.030 | 0.428 |
| None (Table 5.4, column (3)) | Yes | 181 | 0.983 | −0.569 | 0.298 | 0.056 | 0.433 |
| + lnYearsListed and lnAssets | No | 179 | 0.974 | −0.567 | 0.267 | 0.033 | 0.422 |
| + lnYearsListed and lnAssets | Yes | 179 | 0.972 | −0.550 | 0.296 | 0.063 | 0.439 |
| + platform type | No | 179 | 0.971 | −0.552 | 0.267 | 0.038 | 0.398 |
| + platform type | Yes | 179 | 0.970 | −0.541 | 0.294 | 0.066 | 0.410 |
| + home-market variables | No | 156 | 0.981 | −0.565 | 0.268 | 0.035 | 0.375 |
| + home-market variables | Yes | 156 | 0.966 | −0.523 | 0.324 | 0.106 | 0.492 |

*Table C3 (continued). Panel B. Slope of the Indonesian and regional platforms, one platform dropped*

| Platform dropped | Slope |
|---|---:|
| Blibli | 0.906 |
| Bukalapak | 0.400 |
| GoTo on-demand | 0.271 |
| Grab on-demand | 0.393 |
| Tokopedia | 0.428 |

*Table C3 (continued). Panel C. Exact randomization test of the gap in slope (foreign minus Indonesian and regional)*

| Sample | Indonesian and regional platforms | Indonesian slope | Foreign slope | Gap | Labelings | p, exact |
|---|---|---:|---:|---:|---:|---:|
| All platforms | 5 of 31 | 0.399 | 0.986 | 0.587 | 169,911 | 0.003 |
| Marketplaces only | 3 of 16 | 0.268 | 1.112 | 0.844 | 560 | 0.030 |
| Without Blibli | 4 of 30 | 0.906 | 0.986 | 0.080 | 27,405 | 0.384 |

Table C3 shows that the gap in the slope keeps its size as controls are added and is significant with robust errors in the four rows without year effects, but not under the wild bootstrap in any row.

### C.4 The accounting of the 2023 rise in the count (exploratory)

The weighted totals of the two survey files rise by 819 thousand sellers from 2022 to 2023 (BPS's published counts give 821 thousand; BPS 2025a). Net entry, the sellers who began in 2023 less those who stopped, covers 63 percent of the rise if no seller stopped and 44 percent if sellers stopped at 5 percent a year. The rest are sellers with an earlier start year who were newly counted: they outnumber the whole 2022 count by about 306 thousand if no seller stopped, 37 percent of the rise, and by about 458 thousand if sellers stopped at 5 percent a year, 56 percent of the rise. Data are from the BPS survey files, weighted.

The same files size the 2023 rise in online sales value. Giving each kind of seller its typical size in the 2023 file (activity year 2022), new sellers account for 25 to 30 percent of the rise and the extra earlier sellers, sized like chat and social sellers, for 15 to 17 percent, which leaves 53 to 59 percent unaccounted for at these sizes. If the extra sellers and their sales are taken out of the 2023 statistics, the number of businesses grows by 17 percent and sales per business by 14 to 15 percent when no seller stopped, and by 12 percent and 16 to 17 percent when sellers stopped at 5 percent a year. Taking out the sellers but keeping their sales gives 17 against 20 percent and 12 against 25 percent. Returners equal to 10 to 15 percent of the 2022 count would remove the unexplained part of the count, a scenario and not an estimate. Data are from the BPS survey files, weighted.

### C.5 The market-value test, as registered in logs and with simple percentage changes

**Table C4. The market-value test, as registered in logs and with simple percentage changes**

This table reports the market-value test of Section 5.3 in the log changes with which it was registered, beside the simple percentage changes of Section 5.3. Each row gives β~V~, the coefficient on TransValueGrowth, β~m~, the coefficient on TakeRateGrowth, their gap, and one-sided p-values that β~V~ is larger than β~m~ and that β~V~ is above zero. The first row of each pair is the registered version in logs; the second is the simple percentage change of Section 5.3, which is exploratory. Winsorized rows set each change to its 5th and 95th percentiles. Obs. is the number of platform-years. Year effects are included, and standard errors are clustered by company. The main sample is the 28 listed platforms with year-end market values: ACV Auctions, Airbnb, Alibaba, Booking Holdings, Bukalapak, DoorDash, eBay, Etsy, Expedia, Fiverr, Grubhub, Hepsiburada, Jumia, Kaspi.kz, Lyft, Mogu, PDD Holdings, RB Global, Shopify, 1stDibs, The RealReal, Uber, Upwork, Vacasa, Vivid Seats, Waitr, Yatra and Zalando. The second run adds the segment series of Blibli, GoTo, Grab, Rakuten, Sea (Shopee) and Mercado Libre; it is not the main test, because it pairs segment data with whole-company market values. Data are from the London Stock Exchange Group (LSEG) for market values, and transaction value and revenue are from the filings listed under Table B1 and from Airbnb, Inc. (2021–2026), Booking Holdings Inc. (2019–2026), DoorDash, Inc. (2021–2026), Lyft, Inc. (2020–2026) and Uber Technologies, Inc. (2019–2026). Appendix A provides variable definitions in greater detail.

| Sample | Version | Platforms | Obs. | β~V~ | β~m~ | Gap | *p*, gap above zero | *p*, β~V~ above zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Main sample | Logs (registered) | 28 | 138 | 0.600 | 0.334 | 0.266 | 0.202 | 0.002 |
| Main sample | Simple change | 28 | 138 | 0.477 | 0.447 | 0.031 | 0.485 | 0.016 |
| Main sample, winsorized | Logs (registered) | 28 | 138 | 0.872 | 0.473 | 0.399 | 0.162 | <0.001 |
| Main sample, winsorized | Simple change | 28 | 138 | 0.827 | 0.682 | 0.146 | 0.388 | 0.001 |
| Second run, with segments | Logs (registered) | 34 | 162 | 0.630 | 0.071 | 0.559 | 0.004 | <0.001 |
| Second run, with segments | Simple change | 34 | 162 | 0.301 | 0.001 | 0.300 | 0.222 | 0.197 |

Table C4 shows that market value moves with transaction value, and that whether the two coefficients differ depends on the sample and on how growth is measured.

**Table C5. Robustness of Table 5.6: other samples**

This table investigates whether the age association of Table 5.6 depends on how the sample is drawn, with OLS estimates of column (1) of Table 5.6 on four samples. Column (1) is the Indonesian panel (22 platform-years). Column (2) adds GoTo's on-demand business in 2022 and 2023, which includes Vietnam, with the inputs as first collected (24 platform-years). Column (3) keeps the 15 platform-years that are company data for an Indonesian business or segment, without Shopee. Column (4) uses 34 platform-years of eight platforms, with Shopee's regional series and Grab Deliveries and Grab Mobility added. The dependent variable is lnWedge in Panel A, EcoRatio in Panel B and TakeRate (revenue divided by transaction value) in Panel C; the controls are Age, lnAssets, return on assets (ROA) and DebtRatio. The analysis is exploratory, and constants are included but not reported. Appendix A provides variable definitions in greater detail. Standard errors (in parentheses) are heteroskedasticity-robust. ∗∗∗, ∗∗, and ∗ correspond to statistical significance at the 1%, 5%, and 10% levels, respectively. The last row of each panel gives the wild cluster bootstrap p-value for Age, with errors clustered by platform. Column (2) retains the original return on assets and exchange-rate definitions. In column (4), the regional data as each company reports them cover Southeast Asia and, for Shopee, also Taiwan and Brazil. The bootstrap p-value is exact for up to six platforms and uses 9,999 draws for eight. Data are from the company reports and filings identified in Tables B1 and B2.

*Panel A. Dependent variable: lnWedge*

| Variables | (1) | (2) | (3) | (4) |
|---|---:|---:|---:|---:|
| Age | −0.154∗∗∗ | −0.144∗∗ | −0.253∗∗ | −0.126∗ |
|  | (0.056) | (0.058) | (0.118) | (0.065) |
| lnAssets | 0.553∗∗∗ | 0.414∗∗ | 0.555∗∗ | 0.392∗∗ |
|  | (0.152) | (0.164) | (0.264) | (0.155) |
| ROA | −0.506∗∗ | −0.004 | −0.664∗∗ | 0.171 |
|  | (0.225) | (0.436) | (0.285) | (0.465) |
| DebtRatio | −2.604∗∗∗ | −1.648∗ | −2.218 | 1.189 |
|  | (0.694) | (0.973) | (1.710) | (1.123) |
| Sample | Main sample | 24 rows, as first collected | Company-reported rows | Regional data as reported |
| Observations | 22 | 24 | 15 | 34 |
| Adjusted *R*^2^ | 0.501 | 0.331 | 0.373 | 0.385 |
| Age, wild-bootstrap *p* (clustered by platform) | 0.106 | 0.150 | 0.595 | 0.170 |

*Table C5 (continued). Panel B. Dependent variable: EcoRatio*

| Variables | (1) | (2) | (3) | (4) |
|---|---:|---:|---:|---:|
| Age | −9.038∗∗∗ | −8.817∗∗∗ | −20.853∗∗∗ | −7.406∗∗∗ |
|  | (3.332) | (3.353) | (2.838) | (2.679) |
| lnAssets | −16.294∗∗ | −19.815∗∗ | 7.867 | −22.885∗∗∗ |
|  | (8.069) | (8.476) | (12.378) | (7.775) |
| ROA | −16.597 | −0.954 | −15.670 | −0.160 |
|  | (12.522) | (11.886) | (16.216) | (10.266) |
| DebtRatio | −128.761∗∗ | −105.965∗∗ | 16.279 | −71.128∗∗ |
|  | (57.158) | (50.443) | (50.963) | (35.492) |
| Sample | Main sample | 24 rows, as first collected | Company-reported rows | Regional data as reported |
| Observations | 22 | 24 | 15 | 34 |
| Adjusted *R*^2^ | 0.283 | 0.278 | 0.475 | 0.344 |
| Age, wild-bootstrap *p* (clustered by platform) | 0.178 | 0.200 | 0.109 | 0.107 |

*Table C5 (continued). Panel C. Dependent variable: TakeRate*

| Variables | (1) | (2) | (3) | (4) |
|---|---:|---:|---:|---:|
| Age | 0.014∗∗ | 0.014∗∗ | 0.018∗∗ | 0.012∗∗∗ |
|  | (0.006) | (0.005) | (0.008) | (0.004) |
| lnAssets | 0.021∗∗ | 0.026∗∗∗ | 0.011 | 0.033∗∗∗ |
|  | (0.008) | (0.008) | (0.014) | (0.008) |
| ROA | 0.049∗∗∗ | 0.020 | 0.048∗∗ | 0.022 |
|  | (0.017) | (0.026) | (0.024) | (0.023) |
| DebtRatio | 0.169∗∗ | 0.143∗∗ | 0.112 | 0.089 |
|  | (0.066) | (0.062) | (0.083) | (0.056) |
| Sample | Main sample | 24 rows, as first collected | Company-reported rows | Regional data as reported |
| Observations | 22 | 24 | 15 | 34 |
| Adjusted *R*^2^ | 0.527 | 0.460 | 0.309 | 0.445 |
| Age, wild-bootstrap *p* (clustered by platform) | 0.204 | 0.198 | 0.438 | 0.059 |

Table C5 shows that the coefficient on Age keeps its sign in every sample and panel, whereas the coefficients on profitability and debt change size or sign across samples.

**Table C6. The take rate of the three platforms under other assumptions**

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

Table C6 shows that TakeRate of the three platforms stays between 0.068 and 0.082, and Wedge between US$38.939 and US$40.285 billion, in every combination of the two assumptions.

**Table C7. Tables 5.4 and 5.5 with and without return on assets and debt**

This table investigates whether adding return on assets (ROA) and DebtRatio to column (6) of Table 5.4 and to the six columns of Table 5.5 changes the coefficient of interest. Each row gives that coefficient with its heteroskedasticity-robust standard error in parentheses and the number of observations, in three versions: the first specification on all observations, the same specification on the observations that have both statements, and the specification of the main tables with ROA and DebtRatio added. The dependent variable is RevenueGrowth in Table 5.4 and lnWedge or EcoRatio in Table 5.5. Data are from company filings. Appendix A provides variable definitions in greater detail. ∗∗∗, ∗∗, and ∗ correspond to statistical significance at the 1%, 5%, and 10% levels, respectively. The analysis is exploratory.

| Coefficient | First specification, coefficient | N | Same sample, coefficient | N | With ROA and DebtRatio, coefficient | N |
|---|---:|---:|---:|---:|---:|---:|
| Table 5.4, column (6): IndonesiaRegion × TransValueGrowth | −0.552∗∗ (0.267) | 179 | −0.545∗∗ (0.267) | 172 | −0.528∗ (0.273) | 172 |
| Table 5.5, column (1): IndonesiaRegion on lnWedge | −0.075 (0.226) | 202 | −0.173 (0.224) | 193 | −0.272 (0.227) | 193 |
| Table 5.5, column (2): IndonesiaRegion on lnWedge | −0.302 (0.245) | 178 | −0.349 (0.226) | 170 | −0.419∗ (0.228) | 170 |
| Table 5.5, column (3): IndonesiaRegion on lnWedge | 0.080 (0.259) | 178 | −0.068 (0.252) | 170 | −0.143 (0.264) | 170 |
| Table 5.5, column (4): IndonesiaRegion on EcoRatio | 15.214∗∗∗ (1.934) | 202 | 14.698∗∗∗ (1.912) | 193 | 12.403∗∗∗ (2.088) | 193 |
| Table 5.5, column (5): IndonesiaRegion on EcoRatio | 12.939∗∗∗ (1.899) | 178 | 12.648∗∗∗ (1.789) | 170 | 10.701∗∗∗ (2.052) | 170 |
| Table 5.5, column (6): IndonesiaRegion on EcoRatio | 17.092∗∗∗ (1.851) | 178 | 16.372∗∗∗ (1.841) | 170 | 13.901∗∗∗ (2.255) | 170 |

**Table C8. Within platforms, years since listing and the take rate**

This table investigates whether a platform's take rate rises and its ecosystem ratio falls as it matures, within platforms. Each row regresses TakeRate or EcoRatio on lnYearsListed, the natural logarithm of one plus years since listing, with platform fixed effects and, in the second specification, year fixed effects as well, for all 32 platforms, the 27 foreign platforms and the five Indonesian and regional platforms. TakeRate is revenue divided by transaction value, and EcoRatio is winsorized at its 5th and 95th percentiles. Standard errors (in parentheses) are clustered by platform, and the wild cluster bootstrap p-value is in the next column. A platform with one observation drops out of a within estimate. The analysis is exploratory: it was specified after the data were seen. Data are from company annual reports and filings. Appendix A provides variable definitions in greater detail.

| Sample | Dependent variable | Specification | lnYearsListed | Wild-bootstrap *p* | Observations | Platforms |
|---|---|---|---:|---:|---:|---:|
| All platforms | TakeRate | Platform effects | 0.020 (0.009) | 0.038 | 212 | 31 |
| All platforms | TakeRate | Platform and year effects | −0.006 (0.017) | 0.802 | 212 | 31 |
| All platforms | EcoRatio | Platform effects | −1.698 (1.477) | 0.294 | 212 | 31 |
| All platforms | EcoRatio | Platform and year effects | −0.944 (1.359) | 0.506 | 212 | 31 |
| Foreign | TakeRate | Platform effects | 0.018 (0.009) | 0.066 | 192 | 26 |
| Foreign | TakeRate | Platform and year effects | −0.012 (0.019) | 0.674 | 192 | 26 |
| Foreign | EcoRatio | Platform effects | −1.444 (1.584) | 0.419 | 192 | 26 |
| Foreign | EcoRatio | Platform and year effects | −0.348 (1.473) | 0.822 | 192 | 26 |
| Indonesian and regional | TakeRate | Platform effects | 0.041 (0.015) | 0.060 | 20 | 5 |
| Indonesian and regional | TakeRate | Platform and year effects | 0.050 (0.023) | 0.256 | 20 | 5 |
| Indonesian and regional | EcoRatio | Platform effects | −4.665 (1.810) | 0.128 | 20 | 5 |
| Indonesian and regional | EcoRatio | Platform and year effects | −4.555 (5.402) | 0.502 | 20 | 5 |

### C.6 Online sales across provinces, 2020 to 2022 (exploratory)

**Table C9. What explains the growth of online sales across provinces**

This table investigates whether provinces whose count of online sellers grew faster also grew faster in online sales between activity years 2020 and 2022, across 34 provinces, with OLS estimates. The dependent variable in every column is SalesGrowth20to22, the growth of a province's online sales, and growth is the difference in natural logarithms. Panel A regresses it on CountGrowth20to22 in column (1), adds SampleGrowth20to22 in column (2) and lnCount2020 in column (3). Panels B and C repeat the columns for six readings: sales are valued from revenue brackets at low, mid or high values, and the 2020 value is read from the online-revenue bracket (A) or from the revenue bracket times the online share (B). Share of variance is the covariance of SalesGrowth20to22 with CountGrowth20to22 divided by the variance of SalesGrowth20to22. The analysis is exploratory. Data are from the BPS survey files for 2021 and 2023 (licensed). Appendix A provides variable definitions in greater detail. Standard errors (in parentheses) are heteroskedasticity-robust. ∗∗∗, ∗∗, and ∗ correspond to statistical significance at the 1%, 5%, and 10% levels, respectively. The standard errors are the third form of heteroskedasticity-consistent errors (HC3), as in Table 5.8.

*Panel A. Reading A, mid bracket values (the main reading)*

| Variables | (1) | (2) | (3) |
|---|---:|---:|---:|
| CountGrowth20to22 | 1.583∗∗∗ | 1.567∗∗ | 1.565∗∗ |
|  | (0.562) | (0.619) | (0.692) |
| SampleGrowth20to22 |  | −0.028 | −0.041 |
|  |  | (0.214) | (0.669) |
| lnCount2020 |  |  | −0.004 |
|  |  |  | (0.222) |
| Constant | −0.136 | −0.099 | −0.041 |
|  | (0.145) | (0.258) | (3.072) |
| Observations | 34 | 34 | 34 |
| Adjusted *R*^2^ | 0.276 | 0.253 | 0.228 |

*Panel B. Column (2) for six readings of the sales values*

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---:|---:|---:|---:|---:|---:|
| Reading of 2020 | A | A | A | B | B | B |
| Bracket values | Low | Mid | High | Low | Mid | High |
| CountGrowth20to22 | 1.305∗∗ | 1.567∗∗ | 1.599∗ | 1.313∗∗ | 1.327∗∗ | 1.408∗ |
|  | (0.579) | (0.619) | (0.817) | (0.625) | (0.555) | (0.809) |
| SampleGrowth20to22 | −0.196 | −0.028 | −0.106 | −0.115 | 0.032 | −0.039 |
|  | (0.175) | (0.214) | (0.271) | (0.211) | (0.216) | (0.281) |
| Share of variance | 0.208 | 0.188 | 0.124 | 0.181 | 0.184 | 0.119 |
| Observations | 34 | 34 | 34 | 34 | 34 | 34 |

*Panel C. Columns (1) and (3) for six readings of the sales values*

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---:|---:|---:|---:|---:|---:|
| Reading of 2020 | A | A | A | B | B | B |
| Bracket values | Low | Mid | High | Low | Mid | High |
| CountGrowth20to22, column (1) | 1.418∗∗ | 1.583∗∗∗ | 1.660∗∗ | 1.379∗∗ | 1.309∗∗ | 1.431∗ |
|  | (0.549) | (0.562) | (0.766) | (0.605) | (0.533) | (0.793) |
| CountGrowth20to22, column (3) | 1.340∗ | 1.565∗∗ | 1.610∗ | 1.319∗ | 1.303∗∗ | 1.386 |
|  | (0.670) | (0.692) | (0.936) | (0.710) | (0.581) | (0.871) |
| Observations | 34 | 34 | 34 | 34 | 34 | 34 |

Table C9 shows that the coefficient on CountGrowth20to22 is between 1.3 and 1.6 in column (2) in every reading (Panel B), statistically significant at the 5% level in four of the six and at the 10% level in the other two, and that none of the slopes can be told from one. Sales growth contains count growth by construction, so a slope of one would mean that, with the survey's own sample held fixed, sales per seller grew neither faster nor slower where the count grew faster; the estimates do not establish whether that holds. The growth of the survey's own sample is never significant. Adding lnCount2020 (Panel C, column (3)) leaves the slope between 1.30 and 1.61, significant at the 5% level in two of the six readings, at the 10% level in three and not significant in one; without the sample growth (column (1)) it is between 1.31 and 1.66, significant at the 5% level in five readings and at the 10% level in one. In an accounting split of the variance of SalesGrowth20to22, which counts the covariance of its two parts with each, CountGrowth20to22 takes 12 to 21 percent and growth in sales per seller the rest, a split measured with error of unknown direction, because the revenue brackets add noise between provinces and hide differences within each bracket. The main reading, A with mid values and column (2), was named before the models were run. The brackets of the 2023 file add up to 1.9 times BPS's published value for 2022, inside the window of 0.5 to 2 times set before the files were opened, so only the growth of sales is used and not its level. Growth is measured here in logarithms, unlike the simple percentage changes used elsewhere, because only in logarithms does sales growth split exactly into growth in the count and growth in sales per seller. With simple percentage changes, the slope in column (2) is larger, between 2.0 and 5.4 (3.762 in the main reading, p = 0.020), statistically significant at the 5% level in three of the six readings and not significant in the other three, and the growth of the survey's own sample is again never significant. The constant of column (3) has a large standard error because lnCount2020 is not centered. A regression on the national series is not possible: it covers only a few years.

## Appendix D. Registered tests and their outcomes

**Table D1. Registered tests and their outcomes**

This table lists every registered test with what it predicted, when it was registered and what happened. Rp is the Indonesian rupiah. The first column is the label under which each test was registered, for example RBI = the comparison with Bank Indonesia's statistic. BPS is Badan Pusat Statistik (BPS), Statistics Indonesia. A registered test was written down, dated and stored in the repository before the data it concerns were opened. The dates are those of the commits in the registration file, which holds the exact wording and thresholds. Sources: the dated registration files in the project's code archive and the result files in the project's code archive.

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
| F3 | More than one third of formal firms have neither a website nor online tax filing | 3 Oct 2026 | Holds (39.9 percent), after a disclosed coding fix: the first run read "yes, partially" as no for online filing and gave 13.0 percent; the questionnaire counts it as yes |
| X3 | Indonesia's share of firms with neither is the highest of the countries compared | 3 Oct 2026 | Withdrawn as a test (addendum of 16 Oct 2026): published e-filing shares seen at registration already capped every other country below Indonesia. Reported as descriptive (Malaysia 9.1, Thailand 8.7) |
| X2 | Firms with a website file taxes online more often, in at least 3 of 4 countries | 3 Oct 2026 | Holds in 4 of 4 |
| Q1 | The test of H1 with quarterly pairs rejects proportional growth, the registered form of H1 | 7 Oct 2026, before it was run, but after the quarterly series had been built and the annual result was known, so it is a robustness check | Falsified (p = 0.188) |
| M1 | Markets value growth from more transactions more than growth from a higher take rate | 8 Oct 2026, before the market values were pulled | Not supported in the main sample (p = 0.202) and with extreme values winsorized (p = 0.162); holds in the second run of 34 platforms in logs (p = 0.004) but not with simple percentage changes (p = 0.222), and that run mixes segment data with whole-company values |
| M2 | Market value moves with transaction value | 8 Oct 2026 | Holds (p = 0.002) |
| L (P1 to P3) | Large take-rate moves driven by discounts occur only where incentives are at least as large as revenue, that is, where L, incentives divided by revenue, is 1 or more; P1 to P3 are the three parts of this prediction | 2 Oct 2026 | Thin support out of sample: P1 holds on 2 of 2 cases; P3 fails at the main threshold (median move 0.117 against 0.100); rank correlation 0.195, not statistically significant |
| Marketplace tax start | The tax start slips again | 2 Oct 2026 | Withdrawn: collection began on 1 Oct 2026, before the prediction was registered (addendum of 15 Oct 2026) |

Table D1 shows that the entry test (E5) failed and that most registered predictions held: 12 held, 5 failed or were not supported, 2 gave a mixed result and 2 were withdrawn.

## Appendix E. The values behind Figures 5.3 to 5.5

**Growth in 2023, percent (Figure 5.3).** Household spending +9.4; Tokopedia transaction value −8.9; GoTo on-demand transaction value −10.5 (rests on an estimated 2022 value); Bank Indonesia e-commerce −4.7; Momentum Works marketplace estimate +3.5 (calculated from its published levels; its 2024 release states 3.7); Bukalapak transaction value +6.9; Blibli third-party retail transaction value +34.7; Tokopedia revenue +53.2; BPS e-commerce value +40.6; BPS online sellers +27.4. Sources: company filings, Bank Indonesia, BPS, Momentum Works and the national accounts (household spending).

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
