# Chapter 3. Framework and Hypotheses

Three statistics describe online activity, yet they do not measure the same economic object. Transaction value measures the commerce a platform carries. Revenue measures the part of that commerce the platform keeps. National statistics measure online sales across all sellers, whether or not they use a platform. Following the measurement literature, the framework tests each statistic against the activity it is used to represent, as studies of night-time lights do for national income (Henderson, Storeygard and Weil 2012). It starts from the difference between the value a platform processes and the revenue it recognizes, then asks whether that relationship stays stable over time, and whether other sources give the same account.

Figure 3.1 places the three quantities inside one another. Revenue sits inside platform commerce, because a platform keeps only part of each sale. Platform commerce sits inside all online commerce, because many sellers trade outside platforms. Hypothesis 1 (H1) tests the inner link between revenue and platform commerce, whereas Hypothesis 2 (H2) tests the outer link between platform commerce and national online commerce, together with the split of online selling by channel: H2 asks where national online growth comes from, and the channel split shows how much of it passes through platforms.

![Figure 3.1](figures/fig3_1_two_links.png)

**Figure 3.1. Three nested quantities and the two links.** This figure shows the three quantities the thesis compares and the two links it tests. The smallest circle is revenue (R), the part of each sale that a platform keeps. It sits inside platform commerce, the transaction value (V) that passes through platforms, and the space between the two is the invisible wedge (W = V − R). Platform commerce sits inside all online commerce, which includes selling through chat and social media. The arrows on the right mark the two links: on the inner link, H1 asks whether revenue grows faster than transaction value as a platform matures; on the outer link, H2 asks whether national online growth comes mainly from more businesses, and the split of online selling by channel shows how much of it passes through platforms. The circles are conceptual, and their sizes are not to scale.

The framework addresses the two research questions in turn and then the third objective. The first question, how much economic activity remains invisible when digital platforms are measured through their reported revenue, is answered with the three measures of Section 3.2 and the regressions of Section 3.3. The second, when measuring platforms through revenue changes the conclusion about growth, is answered with H1 for the platforms and, for the nation, with H2 and the entry test. The third objective, comparing the platform evidence with the national statistics, is met by comparing their growth and by measuring how online selling divides between marketplaces and other channels, which also shows how far a rule built on platform records can reach.

## 3.1 Terms and rules for comparison

Seven terms recur throughout the thesis. Transaction value, V, is everything bought through a platform in a period, also called the commerce the platform carries. Companies give it different names, and the thesis uses this one term throughout.[^vnames] Revenue, R, is what the platform recognizes as its own income in its accounts. The take rate, m, is revenue divided by transaction value: the share of each sale that the platform keeps. Customer incentives are the discounts, vouchers and other promotions that a platform pays for. Accounting rules normally deduct them from revenue (International Accounting Standards Board 2014), and Tokopedia reports the deduction as a separate line (GoTo Gojek Tokopedia 2024b). Some foreign platforms book them as marketing costs instead, so their revenue is not reduced by them; Appendix C checks that this does not drive the results.

[^vnames]: Sea, for Shopee, and Grab report gross merchandise value (GMV). GoTo reports gross transaction value (GTV) for Tokopedia and its on-demand business and total payments volume (TPV) for GoPay. Blibli and Bukalapak report total processing value, also abbreviated TPV. Each measures the value that passes through the platform. They differ at the edges, for example in whether shipping, tolls and tips or digital goods are included, and Appendix B notes where a company's scope differs.

An online seller, also called a seller or a business, is a business that BPS counts as selling online. The count of online sellers is BPS's estimate of how many there are in a year. First-time entry means that a seller began selling online in the year being measured. Appendix A lists every variable with its symbol, definition and source.

Three rules govern which statistics can be compared. First, transaction value and revenue are paired only when they refer to the same period and the same business, because a take rate built from statistics of different scope would measure the mismatch, not the platform.

Second, each platform is compared only with itself from one year to the next, because companies define transaction value in their own ways (Givoly, Li, Lourie and Nekrasov 2019). Within one company the definition cancels out of the yearly change, as long as the company keeps it.

Third, companies that mainly sell goods themselves are excluded. Such a company reports the whole sale as revenue, while a platform that only arranges the sale reports its fee (International Accounting Standards Board 2014). The two business models differ in kind (Hagiu and Wright 2015), so their take rates cannot be compared.

## 3.2 Three measures

The invisible wedge measures, in currency, the part of transaction value that lies outside a platform's revenue:

```
W_it = V_it − R_it                                   (1)
```

where V_it is the transaction value of platform i in year t and R_it is the revenue it recognizes for the same year and business. The wedge is not an accounting error, because both amounts may appear in the same company report, and it does not measure missing output, because it measures transaction value, not income or value added. It is never negative in the data used here, because revenue is below transaction value in every platform-year, so no absolute value is taken.

To compare platforms of different size, the thesis also expresses the wedge relative to revenue, as the ecosystem ratio:

```
E_it = W_it / R_it = 1 / m_it − 1                     (2)
```

where m_it = R_it / V_it is the take rate, the share of each sale that the platform keeps. The second equality follows from W_it / R_it = (V_it − R_it) / R_it = V_it / R_it − 1 = 1 / m_it − 1. The ecosystem ratio is my own measure. It restates the take rate, the price that platform economics studies (Rochet and Tirole 2003; Hagiu and Wright 2015), as the transaction value that lies outside revenue for each unit of revenue. An ecosystem ratio of 9 means that 9 units of transaction value lie outside revenue for every unit recorded as revenue. Equivalently, the platform keeps 10 percent of each sale. Table 5.1 applies the measures to three platforms in Indonesia in 2023: the wedge is about US$40 billion and the ecosystem ratio about 13.

Because a single ratio does not show whether the relationship holds over time, the thesis also defines growth divergence:

```
D_it = g(R_it) − g(V_it)                              (3)
```

where g(X) is the growth of X from one year to the next, as a share of the first year. A positive D means that revenue grew faster than transaction value, so the take rate rose. A negative D means the reverse. Revenue equals the take rate times transaction value, so D can also be written with the take rate alone:

```
D_it = (1 + g(V_it)) × (m_it − m_i,t−1) / m_i,t−1      (4)
```

where m_i,t−1 is the take rate in the earlier year and m_it the take rate in the later year. If the take rate is steady, D is zero and revenue grows exactly as fast as transaction value.

To illustrate the three measures, consider Tokopedia between 2022 and 2023. Its take rate rose from about 1.5 to about 2.5 percent, so it kept about two thirds more of each sale. Its transaction value fell by about 9 percent and its revenue rose by about 53 percent, so D was 0.911 × 0.682 = 0.621, or 62 percentage points. Its wedge stayed at about 98 percent of transaction value and fell with it, by about 10 percent.

The three measures do different jobs. The wedge gives the size of what revenue leaves out, the ecosystem ratio expresses that size relative to revenue, and growth divergence carries the central test of whether revenue and transaction value keep the same relationship from year to year. All three are readings of one quantity, the take rate, which is what the thesis ultimately tests. The ecosystem ratio is one over the take rate, minus one, and equation (4) shows that growth divergence is the change in the take rate divided by its starting level, scaled by one plus the growth of transaction value. Hence, the ecosystem ratio governs how far a change in the take rate moves revenue growth. A platform that keeps 2 percent of each sale has an ecosystem ratio of 49, and if its transaction value is flat, a rise in its take rate to 3 percent raises its revenue by 50 percent. A platform that keeps 17 percent has an ecosystem ratio near 5, and a rise to 18 percent raises its revenue by about 6 percent. Consequently, a large ecosystem ratio means that ordinary changes in fees or discounts can produce large swings in reported revenue growth.

The take rate itself has two parts:

```
m_it = f_it − s_it                                    (5)
```

where f_it is the fee rate and s_it the incentive rate, both measured against transaction value. A take rate can rise because a platform charges more or because it spends less on discounts and vouchers. Consequently, a cut in incentives raises revenue even when no fee changes.

Equation (5) also shows where a rule acts. Indonesia's cap on ride-hailing commissions acts on the fee rate, whereas its limit on discounts acts on the incentive rate.

## 3.3 What changes the wedge and the ecosystem ratio

Equations (1) to (4) define the wedge and the ecosystem ratio. They do not, however, indicate what moves them; two regressions address this question. The growth regression examines how closely revenue growth follows transaction value growth, and the second regression asks what explains the wedge, the ecosystem ratio and the take rate among the Indonesian platforms alone, and then the wedge and the ecosystem ratio across all platforms. The comparison of take-rate moves is described in Section 3.4.

Revenue grows in proportion to transaction value when a 1 percent increase in transaction value is associated with a 1 percent increase in revenue, which is a slope of one; a nonzero constant adds growth that does not depend on transaction value. Whether fitted revenue growth exceeds transaction value growth depends on both the constant and the slope. Both can be tested in growth rates:

```
RevenueGrowth_it = α + β1 TransValueGrowth_it + β2 IndonesiaRegion_i + β3 (IndonesiaRegion_i × TransValueGrowth_it) + ε_it        (6)
```

where RevenueGrowth_it and TransValueGrowth_it are the simple percentage changes in revenue and transaction value of platform i from year t − 1 to year t, and IndonesiaRegion_i equals one for the five Indonesian and regional platforms (Tokopedia, Blibli, Bukalapak and the on-demand businesses of Grab and GoTo) and zero for the 27 foreign ones. The constant α is the revenue growth of a foreign platform whose transaction value does not grow, β1 is the slope for foreign platforms, β2 is the difference in the constant for the Indonesian and regional group, β3 is the difference in the slope for that group, and ε_it is the error term. If revenue is proportional to transaction value, β1 equals 1 and the group does not matter, so β2 and β3 are zero. With a slope of one, a positive constant means that revenue grows faster than transaction value; otherwise the difference depends on both the constant and the slope. The correlation between the two growth rates measures how closely they move together.

The second regression relates the wedge, the ecosystem ratio and the take rate of the Indonesian platforms alone to their firm-level characteristics, among them return on assets (ROA), and to the Indonesian market, measured by growth in gross domestic product (GDP), unemployment, the consumer confidence index (CCI) of Bank Indonesia or the e-Conomy industry estimate of e-commerce value, a yearly report by Google, Temasek and Bain & Company (2024):

```
Y_it = α + β1 Age_it + β2 lnAssets_it + β3 ROA_it + β4 DebtRatio_it + γ1 Inflation_t + γ2 Market_t + ε_it        (7)
```

where Y_it is the natural logarithm of the wedge in US$ million (lnWedge), the ecosystem ratio (EcoRatio) or the take rate (TakeRate) of platform i in year t. Age_it is the number of years since the platform was founded, lnAssets_it the natural logarithm of the total assets of its company group in US$ million, which measures size without using transaction value, because transaction value is part of the wedge itself, ROA_it the group's net income for the year divided by its total assets, and DebtRatio_it its total liabilities divided by its total assets. Inflation_t is Indonesian consumer-price inflation and Market_t one of four measures of the Indonesian market (GDPGrowth, Unemployment, CCI or lnEcomGMV, the natural logarithm of the e-Conomy estimate), entered one at a time because they are highly correlated; a version with year fixed effects replaces both. The baseline sets γ1 and γ2 to zero; the versions that add Inflation_t and one Market_t at a time are estimated but not tabulated. The constant is α, β1 to β4 and γ1 and γ2 are the coefficients, and ε_it is the error term.

The same question is put to all the platforms together, which adds the group, the type of platform and the conditions of each home market to the firm characteristics of equation (7), and uses years since listing in place of Age:

```
Y_it = α + β1 IndonesiaRegion_i + β2 lnYearsListed_it + β3 lnAssets_it + β4 ROA_it + β5 DebtRatio_it + β6′ Type_i + γ′ Macro_it + δ_t + ε_it        (8)
```

where Y_it is lnWedge or EcoRatio, defined as in equation (7). YearsListed_it is the number of years since the platform listed on a stock exchange, and lnYearsListed_it is ln(1 + YearsListed_it). Age is not used here, and the two measures never enter the same model. lnAssets_it, ROA_it and DebtRatio_it are as in equation (7). Type_i holds the dummy variables OnDemand, Travel, Freelance and Resale, which mark the kind of platform, with marketplace as the base. On-demand platforms arrange rides and deliveries, travel platforms sell trips and stays, freelance platforms connect clients with independent workers, and resale platforms sell used goods for their owners, often by auction. Macro_it holds four measures of the platform's home market, GDPGrowth, Inflation, HouseholdGrowth and PolicyRate: growth in GDP, the value of the goods and services an economy produces in a year, consumer-price inflation, growth in household spending and the central bank's policy rate. The year effects δ_t remove what all platforms share in a year. The constant is α; β1 to β5 and the vector β6 give the association of each platform characteristic with Y_it, γ′ that of each market variable, and ε_it is the error term.

In these regressions, the take rate and its components are not included as regressors. The ecosystem ratio equals one divided by the take rate, minus one, so a regression of the ratio on the take rate would restate an identity and show nothing.

## 3.4 Hypotheses

Two hypotheses follow from the research questions and together test the two links in Figure 3.1. The first asks whether, as a platform matures, its revenue grows faster than the commerce carried within it; the second asks where national online growth comes from, which, together with the split by channel, shows whether the commerce on platforms can stand for national online commerce. For each hypothesis, this section states the main test and the result that would count against it.

Revenue follows transaction value only while the take rate holds steady, that is, while D stays near zero, and a change in pricing, discounts, business model or scope can end that. In the steady case revenue would be a workable proxy for the commerce a platform carries, and the ecosystem ratio would not change. Accordingly, a platform whose take rate rises as it matures would see its revenue outgrow its commerce, and the first hypothesis is stated as follows:

**Hypothesis 1:** As a platform matures, the revenue it recognizes grows faster than its transaction value, so its take rate rises and its ecosystem ratio falls.

H1 is assessed through age associations and within-platform changes in take rates and ecosystem ratios: the coefficients on age in equation (7) and on years since listing in equation (8), and the same test within platforms, which regresses the take rate and the ecosystem ratio on years since listing alone, with platform fixed effects, with and without year fixed effects (Appendix C). The growth regression of equation (6), an ordinary least squares (OLS) regression of revenue growth on transaction value growth, examines how closely revenue growth follows transaction value growth. The comparison of the size of yearly changes in the take rate, measured as simple percentage changes, between the Indonesian and regional platforms and listed platforms abroad, where revenue and transaction value broadly move together, examines whether take-rate movements differ in size between the groups. Proportional growth, a slope of 1 in each group, is the null hypothesis against which H1 is tested, and the form of H1 stated in the approved proposal; a slope far below 1 in Indonesia, or changes far larger in Indonesia than abroad, would reject it, and a take rate that does not rise with years since listing would count against the maturity claim.

National e-commerce value can grow in two ways: existing businesses can sell more (the intensive margin), or more businesses can sell online (the extensive margin; Hummels and Klenow 2005).

This distinction is important for measurement. Growth driven by new sellers can take place in channels that platform accounts do not cover, such as social media and instant messaging, and BPS reports that these are widely used (BPS 2025a). In that case, platform statistics can miss that growth even when every platform reports accurately.

BPS publishes both the number of businesses selling online, N, and their total online sales value, Y. Since Y equals N times the sales per business, a ratio I compute from the two statistics BPS publishes, its growth splits in two:

```
1 + OnlineSalesGrowth_t = (1 + SellerCountGrowth_t) × (1 + SalesPerBusinessGrowth_t)        (9)
```

where OnlineSalesGrowth_t, SellerCountGrowth_t and SalesPerBusinessGrowth_t are the simple percentage changes of Y, N and Y/N from year t − 1 to year t. SellerCountGrowth_t is the extensive margin and SalesPerBusinessGrowth_t the intensive margin. H2 holds if SellerCountGrowth_t is larger than SalesPerBusinessGrowth_t, which is the same as saying that more businesses account for most of the growth. Hence, the second hypothesis is stated as follows:

**Hypothesis 2:** The growth of national e-commerce value comes mainly from more businesses selling online, and less from higher sales per business.

The split in equation (9) is arithmetic. It neither assigns new businesses to channels nor shows whether the businesses in the count are new.

## 3.5 Further analyses

Five further analyses complete the framework without forming hypotheses of their own. Each answers a part of the research questions, or the third objective, that H1 and H2 leave open. These are the entry test, the tracing of large movements, the market values of listed platforms, the channels and reach of platform records, and the comparison of national statistics.

The first, the entry test, bears directly on H2. H2 rests on BPS's count of businesses selling online, and a rise in that count can mean two different things. Either more businesses started selling, or the survey reached businesses that were already selling. A change in how a survey finds its respondents can create a break in a series that looks like real change (van den Brakel, Smith and Compton 2008).

Although the published statistics cannot distinguish the two, the survey can separate first-time entry from the rest of the rise, because it asks every seller in which year it began selling online. The thesis checks what the count contains with a registered test, written down and dated before the survey files were opened.

> **Entry test.** In BPS's survey of online sellers for 2023, at least 21.5 percent of online sellers must report that they began selling online in 2023.

The 21.5 percent threshold follows from simple arithmetic. The published count of online sellers rose by 27.4 percent in 2023 (BPS 2025a). Suppose every extra seller was new and no seller stopped. Then for every 100 sellers a year earlier there were 127.4, and 27.4 of those were new. New sellers would make up 21.5 percent of all sellers, which is 27.4 divided by 127.4.

Sellers who stopped would have to be replaced as well, which only raises the share needed, so the threshold is the smallest share of new sellers that can produce the rise. The entry test does not examine H2 itself; rather, it examines what "more businesses" means.

Recall bias works in favor of passing the test: a seller who began in 2022 but reports 2023 raises the share of new sellers (Neter and Waksberg 1964). Recall error of this kind makes the threshold easier to reach, so a share below it is a conservative finding, provided errors in that direction dominate.

If the share of new sellers falls short, part of the rise is something other than first-time entry, and the survey cannot separate its two possible sources: the survey may have reached more of the sellers who were already there, or sellers may have come back after a pause and kept an old start year. The age of the sellers behind the rise bears on the second reading, because small firms that stop are more often young (McKenzie and Paffhausen 2019).

Across provinces, the thesis regresses the growth of the count on its possible drivers, estimating for province p

```
CountGrowth_p = α + β1 EntryCeiling_p + β2 SampleGrowth_p + β3 lnCount2022_p + ε_p        (10)
```

where CountGrowth_p is the growth of the weighted count of online sellers from 2022 to 2023 (one change for each of the 34 provinces), EntryCeiling_p the growth that first-time entry alone could produce (the share of sellers who began in 2023, divided by one less that share), SampleGrowth_p the growth in the number of survey rows, lnCount2022_p the natural logarithm of the 2022 count, α the constant, β1 to β3 the coefficients and ε_p the error term. A second version replaces the dependent variable with the growth that entry cannot explain, CountGrowth_p minus EntryCeiling_p, and drops EntryCeiling_p from the right-hand side. There are no fixed effects, because each province enters once.

Second, the tracing of large movements asks what moved revenue when it parted from transaction value. Wherever the tests of H1 find a large change in the take rate, the thesis divides the change in revenue into more commerce, higher fees and lower incentives, and asks how much of a revenue move comes from the take rate and how much from the commerce.

Third, the market-value analysis asks whether investors, who price revenue (Bowen, Davis and Rajgopal 2002), treat its two sources alike: growth in transaction value and a change in the take rate (equation (4)). The two sources need not be worth the same, because growth from the take rate has a limit and a higher price to one side of a platform can reduce how much that side uses it (Rochet and Tirole 2003).

The thesis relates the yearly growth of a platform's market value to the two sources of revenue growth, all as simple percentage changes:

```
MarketValueGrowth_it = β_V TransValueGrowth_it + β_m TakeRateGrowth_it + δ_t + ε_it      (11)
```

where MarketValueGrowth_it, TransValueGrowth_it and TakeRateGrowth_it are the simple percentage changes in the year-end market value, transaction value and take rate of platform i from year t − 1 to year t. β_V shows how market value moves with transaction value, β_m how it moves with the take rate, δ_t is a year effect, and ε_it is the error term. Two predictions were registered before the market values were collected. The first is that market value moves with transaction value, so β_V is positive. The second is that investors value growth from more commerce more than growth from a higher take rate, so β_V is larger than β_m. Table C4 gives the version as registered, in logs.

Fourth, the channel analysis asks how far a rule built on platform records reaches. Such a rule reaches only the sellers whose sales pass through a platform, so its reach depends on how online selling divides between marketplaces and channels that no marketplace records, such as messaging apps and social media. The thesis measures that division by sellers and by sales value, counts the marketplace sellers who may be large enough to fall under the marketplace tax, and compares how often marketplace sellers and other sellers keep financial statements, which bears on what platform records can add.

Finally, the comparison of national statistics extends the outer link in Figure 3.1. Platform reports, BPS's survey, Bank Indonesia's statistics and industry estimates measure different things. If two of them move in opposite directions in one year, the conclusion about growth depends on the statistic chosen. The thesis compares growth rates, each in its own unit, and levels only after reconciling what each source covers.
