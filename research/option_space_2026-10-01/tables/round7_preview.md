# Round 7 preview (28 Nov 2026; exploratory, R7 in PREREGISTRATION.md)

## S20: 20 Indonesian rows (Blibli 3P Retail, Bukalapak Group, GoTo on-demand, Grab on-demand, Tokopedia e-commerce segment), 193 international

### T4 growth regressions

| Column | n | TransValueGrowth | IndonesiaRegion x TVG | Age | wild p | p(slope=1) | R2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| (1) Indonesian | 15 | 0.399 (0.281) |  |  | 0.5 | 0.03208284802530316 | 0.094 |
| (1s) Indonesian without Shopee | 15 | 0.399 (0.281) |  |  | 0.5 | 0.03208284802530316 | 0.094 |
| (2) International | 166 | 0.986*** (0.055) |  |  |  | 0.7943958863373157 | 0.802 |
| (3) Pooled | 181 | 0.986*** (0.055) | -0.587** (0.270) |  | 0.42784278427842787 | 0.7954211043511392 | 0.750 |
| (4) Indonesian, controls | 15 | 0.074 (0.426) |  | -0.107 (0.138) | 0.4375 | 0.029665740799942258 | 0.166 |
| (5) International, controls | 157 | 0.958*** (0.053) |  | -0.000 (0.002) |  | 0.4267034216897101 | 0.816 |
| (6) Pooled, controls | 172 | 0.960*** (0.054) | -0.529* (0.274) | -0.000 (0.002) | 0.44904490449044904 | 0.4601517833885229 | 0.760 |
| (5c) International, controls, country FE | 157 | 0.944*** (0.060) |  | 0.001 (0.002) |  | 0.34303696427976993 | 0.834 |
| (6c) Pooled, controls, country FE | 172 | 0.941*** (0.057) | -0.443 (0.284) | 0.001 (0.002) | 0.47024702470247026 | 0.3012086786626318 | 0.774 |

### Take-rate moves (all): means 0.278 vs 0.089, difference 0.189 (Welch two-sided p 0.143; permutation p one-sided 0.0037, two-sided 0.0037); medians 0.224 vs 0.062, 3.64x (p 0.0096); 5 vs 27 platforms
Platform-mean version (Indonesian): mean of platform means 0.492

### T5 determinants: coefficient on Age

| Sample | Dependent | Spec | n | Age | wild p (Age) | TobinQ | CashRatio | Tangibility | adj R2 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Indonesian | lnWedge_w | a0 18 Nov controls | 20 | -0.060 (0.102) | 0.6875 |  |  |  | 0.122 |
| Indonesian | lnWedge_w | a new controls | 18 | 0.078 (0.175) | 0.9375 | -0.496* (0.286) | 2.102 (1.810) | 18.372 (13.441) | 0.254 |
| Indonesian | lnWedge_w | b new controls, year FE | 18 | 0.763* (0.464) | 0.9375 | -1.310 (0.879) | 1.732 (2.515) | 39.250* (23.256) | 0.197 |
| Indonesian | lnWedge_w | c new controls, platform FE | 18 | 0.082*** (0.023) | 0.0625 | 0.090 (0.087) | -0.544* (0.289) | 3.608 (3.127) | 0.990 |
| Indonesian | EcoRatio_w | a0 18 Nov controls | 20 | -8.654* (5.094) | 0.5 |  |  |  | 0.210 |
| Indonesian | EcoRatio_w | a new controls | 18 | -1.545 (5.558) | 0.6875 | -37.539* (21.910) | 79.581 (75.708) | 1424.838 (882.202) | 0.404 |
| Indonesian | EcoRatio_w | b new controls, year FE | 18 | 16.314 (15.563) | 1.0 | -7.874 (26.467) | 164.224** (79.459) | 1805.238** (803.091) | 0.793 |
| Indonesian | EcoRatio_w | c new controls, platform FE | 18 | -13.390 (11.441) | 0.0625 | -47.205 (50.502) | 187.009 (172.015) | 1507.483 (1395.629) | 0.446 |
| Indonesian | TakeRate_w | a0 18 Nov controls | 20 | 0.012 (0.008) | 0.6875 |  |  |  | 0.242 |
| Indonesian | TakeRate_w | a new controls | 18 | 0.023** (0.011) | 0.375 | 0.016 (0.030) | 0.098 (0.129) | 0.298 (1.160) | 0.247 |
| Indonesian | TakeRate_w | b new controls, year FE | 18 | -0.048* (0.026) | 0.8125 | 0.112 (0.072) | 0.148 (0.166) | -2.561 (1.780) | 0.382 |
| Indonesian | TakeRate_w | c new controls, platform FE | 18 | 0.010*** (0.002) | 0.0625 | -0.009* (0.005) | 0.049** (0.024) | 0.911*** (0.160) | 0.994 |
| International | lnWedge_w | a0 18 Nov controls | 173 | -0.014*** (0.005) | 0.33053305330533056 |  |  |  | 0.863 |
| International | lnWedge_w | a new controls | 150 | -0.020*** (0.005) | 0.18281828182818283 | 0.107*** (0.023) | -1.195*** (0.288) | 0.282 (0.581) | 0.927 |
| International | lnWedge_w | b new controls, year FE | 150 | -0.020*** (0.005) | 0.1863186318631863 | 0.109*** (0.024) | -1.192*** (0.320) | -0.299 (0.668) | 0.927 |
| International | lnWedge_w | c new controls, platform FE | 150 | 0.005 (0.011) | 0.7652765276527653 | 0.039*** (0.012) | -0.898*** (0.217) | 0.951 (0.735) | 0.987 |
| International | EcoRatio_w | a0 18 Nov controls | 173 | -0.219*** (0.050) | 0.0887088708870887 |  |  |  | 0.369 |
| International | EcoRatio_w | a new controls | 150 | -0.215*** (0.059) | 0.07530753075307531 | 0.994*** (0.323) | -3.627 (4.841) | 4.946 (9.089) | 0.441 |
| International | EcoRatio_w | b new controls, year FE | 150 | -0.217*** (0.062) | 0.0846084608460846 | 0.942*** (0.359) | -5.616 (4.708) | -2.722 (12.596) | 0.439 |
| International | EcoRatio_w | c new controls, platform FE | 150 | -0.034 (0.160) | 0.8959895989598959 | -0.508** (0.208) | 8.068*** (2.279) | -16.466** (6.953) | 0.903 |
| International | TakeRate_w | a0 18 Nov controls | 173 | 0.002** (0.001) | 0.38963896389638963 |  |  |  | 0.216 |
| International | TakeRate_w | a new controls | 150 | 0.002*** (0.001) | 0.28682868286828683 | -0.006*** (0.003) | 0.046 (0.041) | -0.103 (0.090) | 0.342 |
| International | TakeRate_w | b new controls, year FE | 150 | 0.002*** (0.001) | 0.2952295229522952 | -0.004 (0.003) | 0.089** (0.038) | 0.032 (0.120) | 0.387 |
| International | TakeRate_w | c new controls, platform FE | 150 | 0.006*** (0.001) | 0.041404140414041404 | -0.002* (0.001) | -0.012 (0.016) | -0.163*** (0.040) | 0.957 |
| Pooled | lnWedge_w | a0 18 Nov controls | 193 | -0.013*** (0.005) | 0.3418341834183418 |  |  |  | 0.853 |
| Pooled | lnWedge_w | a new controls | 168 | -0.018*** (0.005) | 0.1923192319231923 | 0.098*** (0.024) | -0.757*** (0.287) | 0.027 (0.600) | 0.920 |
| Pooled | lnWedge_w | b new controls, year FE | 168 | -0.017*** (0.005) | 0.22822282228222823 | 0.097*** (0.025) | -0.695** (0.315) | -0.629 (0.650) | 0.920 |
| Pooled | lnWedge_w | c new controls, platform FE | 168 | 0.016 (0.012) | 0.37173717371737175 | 0.038*** (0.012) | -0.781*** (0.211) | 0.744 (0.774) | 0.985 |
| Pooled | EcoRatio_w | a0 18 Nov controls | 193 | -0.212*** (0.051) | 0.10891089108910891 |  |  |  | 0.531 |
| Pooled | EcoRatio_w | a new controls | 168 | -0.209*** (0.059) | 0.0888088808880888 | 0.975*** (0.325) | -3.579 (4.270) | 4.220 (8.412) | 0.560 |
| Pooled | EcoRatio_w | b new controls, year FE | 168 | -0.205*** (0.061) | 0.10191019101910191 | 0.833** (0.360) | -6.157 (4.041) | -6.283 (12.351) | 0.574 |
| Pooled | EcoRatio_w | c new controls, platform FE | 168 | -0.202 (0.167) | 0.47744774477447743 | -0.462** (0.212) | 6.733*** (2.265) | -12.644* (7.320) | 0.917 |
| Pooled | TakeRate_w | a0 18 Nov controls | 193 | 0.001** (0.001) | 0.41264126412641267 |  |  |  | 0.271 |
| Pooled | TakeRate_w | a new controls | 168 | 0.002*** (0.001) | 0.325032503250325 | -0.007*** (0.002) | 0.044 (0.033) | -0.096 (0.094) | 0.381 |
| Pooled | TakeRate_w | b new controls, year FE | 168 | 0.002*** (0.001) | 0.36383638363836385 | -0.004 (0.002) | 0.080** (0.031) | 0.035 (0.127) | 0.418 |
| Pooled | TakeRate_w | c new controls, platform FE | 168 | 0.007*** (0.001) | 0.024902490249024904 | -0.002** (0.001) | -0.003 (0.016) | -0.182*** (0.039) | 0.954 |

## S22: 22 Indonesian rows (Blibli, Bukalapak, GoPay, GoTo (on-demand), Shopee, Tokopedia), 184 international

### T4 growth regressions

| Column | n | TransValueGrowth | IndonesiaRegion x TVG | Age | wild p | p(slope=1) | R2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| (1) Indonesian | 16 | 0.650** (0.309) |  |  | 0.625 | 0.2563120845502166 | 0.334 |
| (1s) Indonesian without Shopee | 10 | 0.329 (0.225) |  |  | 0.25 | 0.0028191440599393074 | 0.102 |
| (2) International | 158 | 0.950*** (0.048) |  |  |  | 0.2952945977437299 | 0.810 |
| (3) Pooled | 174 | 0.950*** (0.048) | -0.300 (0.296) |  | 0.5771577157715772 | 0.2978347846977404 | 0.771 |
| (4) Indonesian, controls | 16 | 0.260 (0.449) |  | -0.089* (0.053) | 0.03125 | 0.09949505903511828 | 0.458 |
| (5) International, controls | 149 | 0.934*** (0.048) |  | 0.001 (0.002) |  | 0.16839609383132703 | 0.822 |
| (6) Pooled, controls | 165 | 0.936*** (0.048) | -0.276 (0.290) | 0.001 (0.002) | 0.5861586158615861 | 0.18755763926217073 | 0.778 |
| (5c) International, controls, country FE | 149 | 0.934*** (0.056) |  | 0.001 (0.002) |  | 0.24270146816275262 | 0.827 |
| (6c) Pooled, controls, country FE | 165 | 0.940*** (0.057) | -0.278 (0.294) | 0.001 (0.002) | 0.593959395939594 | 0.2943558487581679 | 0.781 |

### Take-rate moves (all): means 0.255 vs 0.081, difference 0.174 (Welch two-sided p 0.105; permutation p one-sided 0.0012, two-sided 0.0012); medians 0.201 vs 0.061, 3.30x (p 0.0023); 6 vs 26 platforms

### Take-rate moves (without Shopee): means 0.270 vs 0.081, difference 0.189 (Welch two-sided p 0.151; permutation p one-sided 0.0024, two-sided 0.0024); medians 0.219 vs 0.061, 3.59x (p 0.0031); 5 vs 26 platforms
Platform-mean version (Indonesian): mean of platform means 0.392

### T5 determinants: coefficient on Age

| Sample | Dependent | Spec | n | Age | wild p (Age) | TobinQ | CashRatio | Tangibility | adj R2 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Indonesian | lnWedge_w | a0 18 Nov controls | 22 | -0.151** (0.063) | 0.21875 |  |  |  | 0.476 |
| Indonesian | lnWedge_w | a new controls | 20 | -0.221*** (0.079) | 0.4375 | -0.052 (0.054) | -2.028*** (0.762) | -14.023** (5.932) | 0.662 |
| Indonesian | lnWedge_w | b new controls, year FE | 20 | -0.322*** (0.079) | 0.5 | -0.096 (0.149) | -2.246 (1.698) | -19.333* (9.990) | 0.738 |
| Indonesian | lnWedge_w | c new controls, platform FE | 20 | 0.164*** (0.040) | 0.09375 | 0.085*** (0.017) | 0.009 (0.419) | 9.844*** (3.154) | 0.993 |
| Indonesian | EcoRatio_w | a0 18 Nov controls | 22 | -10.314*** (3.228) | 0.1875 |  |  |  | 0.393 |
| Indonesian | EcoRatio_w | a new controls | 20 | -17.368*** (4.126) | 0.09375 | -2.198 (1.747) | -115.320*** (41.952) | -61.329 (377.744) | 0.645 |
| Indonesian | EcoRatio_w | b new controls, year FE | 20 | -21.258*** (2.298) | 0.125 | -7.925 (6.314) | -23.608 (99.613) | 495.460 (606.862) | 0.789 |
| Indonesian | EcoRatio_w | c new controls, platform FE | 20 | 0.174 (11.687) | 0.890625 | -7.303 (6.735) | 91.513 (138.016) | -214.195 (1083.489) | 0.727 |
| Indonesian | TakeRate_w | a0 18 Nov controls | 22 | 0.013** (0.006) | 0.15625 |  |  |  | 0.479 |
| Indonesian | TakeRate_w | a new controls | 20 | 0.018*** (0.007) | 0.3125 | 0.000 (0.002) | 0.087 (0.064) | 0.106 (0.441) | 0.490 |
| Indonesian | TakeRate_w | b new controls, year FE | 20 | 0.021*** (0.008) | 0.5 | 0.014 (0.015) | 0.335* (0.184) | 1.178 (0.993) | 0.348 |
| Indonesian | TakeRate_w | c new controls, platform FE | 20 | 0.012*** (0.003) | 0.09375 | 0.000 (0.002) | -0.000 (0.034) | 0.356 (0.271) | 0.989 |
| International | lnWedge_w | a0 18 Nov controls | 164 | -0.015*** (0.005) | 0.30563056305630565 |  |  |  | 0.857 |
| International | lnWedge_w | a new controls | 141 | -0.021*** (0.005) | 0.15041504150415042 | 0.111*** (0.023) | -1.070*** (0.303) | 0.338 (0.579) | 0.925 |
| International | lnWedge_w | b new controls, year FE | 141 | -0.021*** (0.005) | 0.1494149414941494 | 0.108*** (0.024) | -1.023*** (0.333) | -0.258 (0.672) | 0.925 |
| International | lnWedge_w | c new controls, platform FE | 141 | 0.003 (0.011) | 0.8552855285528553 | 0.028** (0.011) | -0.690*** (0.223) | 0.559 (0.717) | 0.988 |
| International | EcoRatio_w | a0 18 Nov controls | 164 | -0.223*** (0.050) | 0.11421142114211422 |  |  |  | 0.412 |
| International | EcoRatio_w | a new controls | 141 | -0.233*** (0.058) | 0.036203620362036205 | 1.098*** (0.309) | -7.991** (3.877) | 4.570 (9.210) | 0.524 |
| International | EcoRatio_w | b new controls, year FE | 141 | -0.238*** (0.060) | 0.05510551055105511 | 1.146*** (0.320) | -8.872** (4.191) | 2.328 (12.138) | 0.500 |
| International | EcoRatio_w | c new controls, platform FE | 141 | 0.020 (0.148) | 0.9444944494449445 | -0.236 (0.154) | 4.644*** (1.604) | -8.966 (6.481) | 0.930 |
| International | TakeRate_w | a0 18 Nov controls | 164 | 0.001* (0.001) | 0.5016501650165016 |  |  |  | 0.223 |
| International | TakeRate_w | a new controls | 141 | 0.002*** (0.001) | 0.31173117311731174 | -0.007*** (0.003) | 0.086** (0.037) | -0.085 (0.088) | 0.356 |
| International | TakeRate_w | b new controls, year FE | 141 | 0.002*** (0.001) | 0.35123512351235125 | -0.004 (0.003) | 0.118*** (0.038) | 0.033 (0.123) | 0.378 |
| International | TakeRate_w | c new controls, platform FE | 141 | 0.006*** (0.001) | 0.045004500450045004 | -0.003* (0.001) | -0.003 (0.017) | -0.178*** (0.043) | 0.956 |
| Pooled | lnWedge_w | a0 18 Nov controls | 186 | -0.011** (0.005) | 0.44884488448844884 |  |  |  | 0.843 |
| Pooled | lnWedge_w | a new controls | 161 | -0.014*** (0.005) | 0.32653265326532654 | 0.093*** (0.025) | -0.543 (0.352) | -0.072 (0.603) | 0.911 |
| Pooled | lnWedge_w | b new controls, year FE | 161 | -0.014*** (0.006) | 0.32353235323532353 | 0.096*** (0.025) | -0.387 (0.389) | -0.605 (0.673) | 0.911 |
| Pooled | lnWedge_w | c new controls, platform FE | 161 | 0.005 (0.011) | 0.7437743774377438 | 0.030*** (0.010) | -0.662*** (0.191) | 0.535 (0.718) | 0.988 |
| Pooled | EcoRatio_w | a0 18 Nov controls | 186 | -0.153*** (0.054) | 0.25452545254525455 |  |  |  | 0.541 |
| Pooled | EcoRatio_w | a new controls | 161 | -0.148** (0.064) | 0.21792179217921792 | 0.967*** (0.322) | -4.457 (4.814) | 2.368 (8.400) | 0.580 |
| Pooled | EcoRatio_w | b new controls, year FE | 161 | -0.148** (0.068) | 0.2585258525852585 | 1.078*** (0.327) | -4.703 (5.130) | -0.364 (11.464) | 0.567 |
| Pooled | EcoRatio_w | c new controls, platform FE | 161 | -0.009 (0.149) | 0.9770977097709771 | -0.189 (0.151) | 5.787*** (1.636) | -8.941 (6.384) | 0.952 |
| Pooled | TakeRate_w | a0 18 Nov controls | 186 | 0.001 (0.001) | 0.5512551255125513 |  |  |  | 0.308 |
| Pooled | TakeRate_w | a new controls | 161 | 0.002** (0.001) | 0.4075407540754075 | -0.007*** (0.002) | 0.059* (0.031) | -0.075 (0.086) | 0.420 |
| Pooled | TakeRate_w | b new controls, year FE | 161 | 0.001* (0.001) | 0.47964796479647964 | -0.005** (0.002) | 0.083*** (0.032) | 0.049 (0.121) | 0.440 |
| Pooled | TakeRate_w | c new controls, platform FE | 161 | 0.006*** (0.001) | 0.04200420042004201 | -0.003** (0.001) | -0.007 (0.016) | -0.172*** (0.042) | 0.960 |

