# Weather-Aware Maritime Route Refinement Using Hybrid Crayfish–RIME Optimization: A Case Study

**Dang Long Ngu¹, Nguyen Tran Nhu Nguyet¹, Nguyen Phuong Thuy¹, Nguyen Hai Yen¹***

*¹Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam*  
*\*Corresponding author: Email and phone to be entered at portal submission*


## Abstract

Reducing fuel consumption and greenhouse gas emissions is a central priority in maritime transport, yet the shortest geographic path rarely minimizes estimated energy use when ocean currents and sea states vary along a voyage. This case study investigates weather-aware coastal route refinement—adjusting an existing reference corridor rather than generating routes from scratch—using a hybrid Crayfish Optimization Algorithm and RIME (COA–RIME) optimizer on the Hai Phong–Cai Mep coastal corridor (Vietnam). We integrate Natural Earth 1:10m land polygons, Copernicus Marine daily surface ocean currents, and ERA5 hourly wind and significant wave height datasets into a reproducible five-waypoint evaluator with hard land-avoidance and soft wave-risk constraints under a simplified constant-power vessel model. Within each iteration, COA–RIME partitions a shared population of 20 normalized ten-dimensional vectors into equal COA and RIME sub-populations executed sequentially with immediate global-best sharing under a unified budget of 300 function evaluations (FE) per run. Benchmarked against standalone COA and RIME across five near-reference (informed) seeds and two randomized seeds, all three methods locate feasible routes in 5/5 informed runs, where COA–RIME achieves the lowest mean estimated fuel consumption of 58.98 t (sample standard deviation SD = 0.87 t; 4/5 runs lower than the 59.55 t reference route), compared with 60.24 ± 1.58 t for COA and 61.34 ± 2.55 t for RIME, primarily by exploiting favorable southward coastal currents. Under randomized initialization, however, COA–RIME fails to locate a feasible route (0/2 runs) compared with 1/2 each for COA and RIME, and mild sea states (maximum wave height ≤ 1.42 m) prevent testing severe-weather avoidance. Accordingly, these exploratory findings indicate promising corridor-refinement capability near an existing baseline, while remaining strictly bounded by small sample size, seeded initialization, single-departure historical data, and a simplified vessel model unsuitable for operational navigation.

**Keywords:** *Crayfish Optimization Algorithm; RIME; Maritime route refinement; Weather-aware routing; Hybrid metaheuristics.*


## 1. Introduction


### 1.1. Background and motivation

Maritime shipping carries the majority of international seaborne trade and accounts for approximately 2.89% of global anthropogenic greenhouse gas (GHG) emissions, creating strong regulatory and economic incentives to reduce vessel fuel consumption [1]. While fleet renewal, alternative fuels, and hull-propulsion retrofits require substantial capital expenditure and multi-year lead times, operational measures—particularly voyage optimization and weather routing—offer an immediately deployable lever for reducing fuel burn and tank-to-wake CO2 emissions on existing vessels [2, 3].

In weather-aware maritime routing, the shortest navigable geometric trajectory does not necessarily minimize fuel consumption. Surface ocean currents alter a vessel's speed over ground (SOG) relative to its speed through water (STW), shortening or lengthening total engine operating hours depending on whether the ship transits with or against prevailing flows, whereas significant wave height (Hs) and wind govern added resistance and navigational safety margins [2, 4]. Consequently, modest lateral detours away from a conventional coastal track into stronger favorable currents—or away from rough sea states—can yield lower total estimated fuel consumption even when total sailed distance increases slightly [5, 6].


### 1.2. Research problem and gap

Optimizing continuous waypoint coordinates along indented coastal corridors presents two distinct challenges. First, irregular coastlines, islands, and narrow offshore corridors create non-convex feasible regions in which unconstrained perturbations of waypoint longitude and latitude frequently intersect land polygons [7, 8]. Second, coupling time-evolving gridded metocean fields with high-resolution vector land checks makes each candidate route evaluation computationally expensive, strictly limiting the feasible number of function evaluations (FE) available to population-based optimizers.

In this context, it is essential to distinguish between from-scratch route generation (discovering a navigable corridor across an open bounding box without prior geographic guidance) and maritime route refinement (locally adjusting an existing navigable reference corridor to exploit favorable metocean conditions). While graph-based planners (e.g., 3D Dijkstra and dynamic programming) and evolutionary metaheuristics have been widely applied to ship routing [5–9], two recently introduced continuous metaheuristics—the bio-inspired Crayfish Optimization Algorithm (COA) [11] and the physics-based RIME algorithm [12]—remain lightly examined in reproducible maritime route-refinement case studies driven by real reanalysis datasets under tight evaluation budgets. Rather than claiming absolute novelty of combining COA and RIME across all domains, this case study investigates whether a transparent, budget-matched split-population COA–RIME hybrid can refine an existing Vietnamese coastal reference corridor more effectively than standalone COA and RIME, while explicitly diagnosing its failure boundary under unseeded randomized initialization.


### 1.3. Research objectives and questions

The objective of this study is to construct and empirically evaluate a reproducible weather-aware route-refinement pipeline integrating historical environmental datasets with a split-population hybrid COA–RIME optimizer on the Hai Phong–Cai Mep coastal voyage. Specifically, the investigation addresses three research questions:

- **RQ1:** Under near-reference initialization, what estimated fuel consumption does hybrid COA–RIME achieve compared with the manual coastal reference route (R01), standalone COA, and standalone RIME under an equal 300 FE budget?
- **RQ2:** How does feasible-route discovery change between near-reference initialization (Scenario A) and fully randomized initialization (Scenario B) across the executed runs?
- **RQ3:** Which modeling assumptions and experimental design limitations constrain the interpretation and generalizability of the exploratory results?

### 1.4. Contributions and paper organization

Within the scope of a single-corridor case study, this paper provides three bounded contributions: (1) a reproducible data-integration and route-evaluation pipeline coupling Natural Earth 1:10m land polygons, Copernicus Marine surface currents, and ERA5 hourly wind and wave reanalyses with explicit hard/soft constraint auditing; (2) a fully specified, code-verified split-population hybrid COA–RIME strategy with exact FE accounting and symmetric search-space normalization; and (3) an exploratory empirical comparison across 21 logged runs (15 near-reference and 6 randomized) that documents both corridor-refinement gains via favorable currents and explicit feasibility limits under unseeded initialization. The remainder of this paper is organized as follows: Section 2 reviews related literature; Section 3 defines the case study, datasets, and mathematical formulation; Section 4 details standalone COA, RIME, and the hybrid strategy; Section 5 specifies the experimental protocol; Section 6 presents and discusses the empirical results, convergence behavior, and limitations; and Section 7 concludes the study.


## 2. Related Work


### 2.1. Weather-aware and fuel-efficient maritime routing

Weather-aware ship voyage optimization spans a broad taxonomy of objectives, environmental inputs, and vessel models [2]. A fundamental distinction separates speed-only optimization along a fixed track from joint spatial-route optimization. Studies focusing on speed profiling optimize engine power or sailing speed along prescribed sea lanes using cubic or empirically calibrated fuel-speed curves [3, 4], whereas spatial weather-routing studies modify geographic waypoints—often jointly with speed—to balance fuel consumption, estimated time of arrival (ETA), and structural or seakeeping safety [2, 5, 6].

Across spatial routing methods, deterministic graph-search and dynamic programming frameworks have demonstrated strong reliability on structured ocean grids. Mannarini et al. [7] developed VISIR-I using graph-based shortest-path search over wave forecasts to compute least-time nautical routes with intact-stability wave safety constraints. Zaccone et al. [6] formulated safe, energy-efficient ship voyage optimization via 3D dynamic programming over discretized space-time grids, incorporating seakeeping limits and forecast weather fields. Similarly, Wang et al. [5] introduced a three-dimensional Dijkstra's algorithm (3DDA) combining spatial waypoints and speed variations over ECMWF weather fields, achieving at least 5% fuel reductions on full-scale container-ship validation voyages while controlling ETA and structural damage. Although deterministic grid methods guarantee optimality with respect to the chosen discretization, their route geometry is bound to discrete node-edge resolutions and grid complexity grows rapidly when finer coastal resolution is required [2, 6].


### 2.2. Constrained route optimization and metaheuristics

To search continuous waypoint coordinates without fixed spatial grids, researchers have applied evolutionary and swarm-based metaheuristics. Vettor and Guedes Soares [8] designed a multi-objective evolutionary weather-routing system optimizing fuel consumption, voyage duration, and rough-weather risk using forecast wave fields and vessel response characteristics. Kuhlemann and Tierney [9] proposed a weather-aware genetic algorithm (GA) tailored to realistic sea routes, employing specialized crossover, mutation, and repair operators to avoid land crossings while minimizing fuel consumption over gridded metocean fields.

In continuous waypoint representations, geographic land polygons impose severe hard constraints: randomly generated waypoints frequently yield infeasible trajectories crossing coastlines or islands. Feasibility-first constraint handling [10] addresses this by strictly ranking every feasible solution ahead of every infeasible candidate while sorting infeasible solutions by total constraint violation to guide search toward the feasible domain. Nevertheless, under tight FE budgets in narrow coastal corridors, unguided random initialization can still suffer high early infeasibility rates unless paired with domain-informed initialization or explicit geometric repair [9, 10].


### 2.3. Crayfish Optimization Algorithm and RIME

The Crayfish Optimization Algorithm (COA), introduced by Jia et al. [11], is a bio-inspired swarm metaheuristic modeled on three temperature-regulated behaviors of freshwater crayfish: summer resort (moving toward a shaded cave when ambient temperature exceeds 30 °C), competition (inter-individual cave contention), and foraging (direct approach or food-tearing movement when temperature is ≤ 30 °C). Temperature acts as a stochastic regime switch balancing broad exploration and cave-directed convergence, controlled by a linearly decreasing step factor.

RIME, proposed by Su et al. [12], is a physics-based optimization algorithm simulating soft-rime and hard-rime ice accretion. Soft-rime search perturbs decision coordinates around the current global best with an oscillating directional factor and increasing attachment probability, while hard-rime puncture performs fitness-normalized coordinate crossover directly from the global best, followed by positive-greedy selection. From a design-hypothesis perspective, COA's multi-regime directional moves and RIME's coordinate-wise condensation and puncture around the incumbent best represent complementary search dynamics for continuous waypoint refinement; however, whether their combination improves performance on a specific constrained routing instance must be verified empirically rather than assumed from benchmark behavior alone.


### 2.4. Research positioning

Table 1 summarizes representative studies across grid-based planners, evolutionary ship routing, fuel-speed modeling, and the two base metaheuristics. Positioning within this landscape, our case study narrows its claim to continuous five-waypoint route refinement along a single historical coastal corridor (Hai Phong–Cai Mep), integrates three open geoscientific datasets under a frozen evaluator, compares standalone COA, standalone RIME, and a split-population COA–RIME hybrid under strict 300 FE parity, and explicitly retains randomized-initialization trials as a diagnostic boundary test rather than claiming general route-generation capability.


**Table 1. Summary of representative related studies and positioning of the present case study.**

| Study / Year | Routing task / Method | Environmental inputs | Objective / Constraints | Evaluation / Relevant gap |
| --- | --- | --- | --- | --- |
| Psaraftis & Kontovas (2013) [3] | Speed optimization taxonomy (fixed route) | Weather/sea-state factors (review) | Fuel & emissions vs. speed/payload | Focuses on speed models rather than spatial waypoint refinement. |
| Bialystocki & Konovessis (2016) [4] | Statistical fuel-speed curve regression | Noon reports, wind/sea-state logs | Fuel consumption estimation | Empirical static regression; does not optimize route geometry. |
| Mannarini et al. (2016) [7] | Route generation; VISIR-I graph search | Wave forecasts (Hs, direction) | Least time; wave stability & land mask | Discrete graph grid; small-vessel least-time focus. |
| Vettor & Guedes Soares (2016) [8] | Weather routing; Multi-obj. EA (MOEA) | Forecast wave fields & vessel model | Fuel, ETA, rough-weather risk; land | Strong multi-objective framework; requires calibrated vessel RAO. |
| Zaccone et al. (2018) [6] | Route & speed; 3D Dynamic Programming | Forecast wave/wind maps | Fuel & safety; seakeeping & ETA | Discrete space-time grid; resolution limited by grid density. |
| Wang et al. (2019) [5] | Voyage opt.; 3D Dijkstra (3DDA) | ECMWF wind/wave + full-scale data | Fuel, structural damage, ETA | Achieved ≥5% fuel savings; graph-grid discretization overhead. |
| Kuhlemann & Tierney (2020) [9] | Realistic sea routing; tailored GA | Gridded ocean currents, wind, waves | Fuel minimization; land avoidance | Uses custom GA repair operators; COA/RIME not evaluated. |
| Jia et al. (2023) [11]; Su et al. (2023) [12] | General continuous opt.; COA & RIME | Mathematical & engineering benchmarks | Unconstrained / standard constrained | Not benchmarked on coastal metocean route refinement. |
| **Present study (2026)** | **Coastal route refinement; Hybrid COA–RIME** | **Natural Earth 1:10m, ERA5, Copernicus** | **Est. fuel (t); hard land/weather, soft wave/detour** | **Case study (300 FE); tests both near-ref. and random init. limits.** |


## 3. Case Study and Problem Formulation


### 3.1. Study area and reference route

The case study models a southbound domestic coastal voyage in Vietnam from the Hai Phong approach point (106.8333°E, 20.6667°N) to the Cai Mep–Thi Vai approach point (107.0800°E, 10.4200°N) within the WGS84 (EPSG:4326) geographic bounding box [105.0°E, 111.0°E] × [9.0°N, 22.0°N]. Departure is fixed at the historical UTC timestamp 2024-10-10T00:00:00Z, with environmental data spanning five days (2024-10-10T00:00:00Z to 2024-10-14T23:00:00Z, 120 hours), providing sufficient temporal margin for a ~62–72 h coastal transit.

Because operational Automatic Identification System (AIS) tracks were not available, a manual coastal reference route (R01) was constructed in data/routes/manual_routes.json as a fixed modelling baseline following the Vietnamese coastline offshore with 11 total vertices (origin, nine intermediate vertices, and destination). Evaluated through the exact same route evaluator used for all optimization candidates, R01 has a WGS84 geodesic length of 779.60 NM (1,443.82 km), an estimated voyage duration of 62.69 h, an estimated fuel consumption of 59.5545 t (reported as 59.55 t), estimated tank-to-wake CO2 emissions of 185.45 t, and zero hard or soft constraint violations. To seed the five-waypoint optimization representation in Scenario A, five representative intermediate vertices of R01—termed seed vector TC01: (107.50°E, 20.20°N), (109.50°E, 15.00°N), (109.80°E, 12.00°N), (107.80°E, 10.20°N), and (106.97°E, 10.34°N)—were extracted as the perturbation center (775.55 NM, zero violations). Both the origin/destination approach points and R01/TC01 are explicit research assumptions and do not represent official shipping lanes.


### 3.2. Environmental datasets and preprocessing

Four open geoscientific layers from three primary providers (Natural Earth, ECMWF ERA5, and Copernicus Marine Service) were downloaded on 23 October 2026 and normalized onto consistent WGS84 latitude/longitude/UTC NetCDF files without replacing missing coastal values with zero (Table 2). All datasets retain NaN on masked land cells: ERA5 10 m wind (0.25° hourly) has 0.00% missing values across the bounding box, whereas ERA5 significant wave height (0.5° hourly) and Copernicus Marine GLORYS12V1 surface currents (0.083° daily mean at 0.494 m depth) exhibit 49.00% and 50.46% land-masked cells, respectively, matching the mainland Vietnam and Hainan land area inside the domain.

Crucially, the evaluator does not use a static weather snapshot; instead, it performs dynamic time-marching along the trajectory. Starting from t0 = 2024-10-10T00:00:00Z, each route leg is subdivided into sub-intervals of length ≤ 5.0 NM, and at the start of every sub-interval k, wind, wave, and current fields are queried at the vessel's instantaneous position (φ_k, λ_k) and updated UTC timestamp t_k using nearest-neighbor lookup in space and time (xarray.sel(..., method='nearest')). Because the 0.5° ERA5 wave grid can mask nearshore sea points, a traceable coastal fallback searches for the nearest valid sea wave cell within 30.0 NM; if none exists, the query returns invalid. Wind and wave validity are mandatory (missing data triggers a hard violation), whereas surface currents are treated as optional (if current uo/vo is NaN at a nearshore point, SOG defaults to STW without inventing zero current). Figure 1 illustrates the study domain, surface current speed and vectors on 2024-10-10, R01, and TC01.


**Table 2. Environmental and geographic data sources, resolutions, and preprocessing contract.**

| Dataset / Source | Product ID & Version | Variables (Units) | Spatial / Temporal Res. | Window & Access (UTC) | Preprocessing & Missing-Value Policy |
| --- | --- | --- | --- | --- | --- |
| Natural Earth Land [15] | ne_10m_land v5.1.1 | Polygon geometry (WGS84) | 1:10m vector / Static | Global static; accessed 2026-10-23 | Preloaded polygon rings + bounding boxes; research screening only. |
| ERA5 Wind (ECMWF) [13] | reanalysis-era5-single-levels (expver=0001) | u10, v10 (m/s) | 0.25° × 0.25° / Hourly (120 steps) | 2024-10-10 00Z – 10-14 23Z; acc. 2026-10-23 | Mandatory validity check; 0.00% missing; nearest cell/time lookup; not applied to drag. |
| ERA5 Waves (ECMWF) [13] | reanalysis-era5-single-levels (expver=0001) | swh / Hs (m) | 0.50° × 0.50° / Hourly (120 steps) | 2024-10-10 00Z – 10-14 23Z; acc. 2026-10-23 | Mandatory; 49.00% land-masked (retained NaN); nearest valid sea cell fallback ≤ 30 NM. |
| Copernicus Currents [14] | GLOBAL_MULTIYEAR_PHY_001_030 (v202311) | uo, vo (m/s) at 0.494 m | 0.083° × 0.083° / Daily mean (5 steps) | 2024-10-10 – 2024-10-14; acc. 2026-10-23 | Optional; 50.46% land-masked (retained NaN); nearest cell/day; missing → SOG = STW. |

*URLs: Natural Earth (naturalearthdata.com/downloads/10m-physical-vectors/10m-land/); ERA5 (cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels); Copernicus Marine (data.marine.copernicus.eu/product/GLOBAL_MULTIYEAR_PHY_001_030/services).*


![Figure 1. Study area (9–22°N, 105–111°E), Copernicus Marine surface current speed and velocity vectors on 2024-10-10, manual reference route R01 (11 vertices), and the five-waypoint seed center TC01 used for Scenario A.](figures/Fig1_study_area.png)
*Figure 1. Study area (9–22°N, 105–111°E), Copernicus Marine surface current speed and velocity vectors on 2024-10-10, manual reference route R01 (11 vertices), and the five-waypoint seed center TC01 used for Scenario A.*


### 3.3. Route representation and decision variables

Each candidate route consists of fixed origin P_0 = (106.8333°E, 20.6667°N), fixed destination P_6 = (107.0800°E, 10.4200°N), and K = 5 ordered intermediate waypoints P_1, ..., P_5. Encoding each intermediate waypoint by its longitude λ_k and latitude φ_k yields a continuous decision vector of dimension D = 2K = 10:

$$
x_phys = [λ_1, φ_1, λ_2, φ_2, λ_3, φ_3, λ_4, φ_4, λ_5, φ_5] ∈ R^10 \qquad (1)
$$

bounded by λ_k ∈ [105.0°, 111.0°] and φ_k ∈ [9.0°, 22.0°]. Because longitude and latitude span unequal numerical ranges (6° vs. 13°) and positive geographic coordinates caused excessive boundary clipping in unnormalized pilot tests (specifically under COA's multiplicative tearing term and RIME's condensation term), the RouteAdapter maps every coordinate linearly onto a symmetric normalized search cube z ∈ [-1, 1]^10 before optimization and decodes back to geographic coordinates prior to evaluation:

$$
z_j = 2 (x_j − l_j) / (u_j − l_j) − 1,   x_j = l_j + 0.5 (z_j + 1)(u_j − l_j),   j = 1, ..., 10 \qquad (2)
$$

Waypoints are connected sequentially from P_0 through P_5 to P_6 along great-circle arcs (spherical linear interpolation) subdivided so that every consecutive sub-interval satisfies Δd_m ≤ 5.0 NM. Exact geodesic distances Δd_m on the WGS84 ellipsoid are computed via Vincenty's inverse formula [16] (with Haversine fallback if non-convergent) and converted to nautical miles using 1 NM = 1,852 m.


### 3.4. Vessel model and fuel consumption estimation

To isolate optimizer behavior under a transparent, deterministic benchmark, a simplified constant-power Handysize bulk carrier model (handysize_40000dwt_toy_v1, 40,000 DWT label) is fixed in ship.json: constant speed through water V_STW = 12.0 kn, constant service power P = 5,000 kW, constant specific fuel oil consumption SFOC = 190 g/kWh (equivalent to a constant fuel burn rate of 0.95 t/h), Heavy Fuel Oil (HFO) fuel type, and provisional tank-to-wake CO2 emission factor C_F = 3.114 tCO2/t-fuel [1]. These parameters are explicit modelling assumptions and are not calibrated against sea-trial or noon-report measurements of a real vessel.

For each sub-interval m from point a_m to b_m with geodesic length Δd_m (NM) and unit local east-north heading vector u_m = (u_E,m, u_N,m), the along-track ocean current component v_curr,m (kn) is obtained by projecting the Copernicus Marine surface velocity (u_o,m, v_o,m) (m/s) onto u_m and multiplying by c_kn = 1.9438444924406 kn/(m/s):

$$
v_curr,m = (u_o,m · u_E,m + v_o,m · u_N,m) · 1.9438444924406 \qquad (3)
$$

$$
V_SOG,m = V_STW + v_curr,m  (if u_o,m, v_o,m valid; else V_STW) \qquad (4)
$$

If V_SOG,m ≤ 0, a hard violation (NON_POSITIVE_SOG) is triggered. Otherwise, sub-interval duration Δt_m (h), cumulative clock timestamp t_{m+1}, sub-interval fuel ΔF_m (t), total estimated fuel F(x) (t), and estimated tank-to-wake CO2 emissions E_CO2(x) (t) are computed sequentially across all M sub-intervals:

$$
Δt_m = Δd_m / V_SOG,m,   t_{m+1} = t_m + Δt_m,   ΔF_m = (P · SFOC · Δt_m) / 10^6 \qquad (5)
$$

$$
F(x) = Σ_{m=1}^{M} ΔF_m,   E_CO2(x) = C_F · F(x) \qquad (6)
$$

Notably, wind (u10, v10) and wave height (Hs) do not modify V_SOG or P in this version; fuel reductions arise exclusively from reducing total voyage time via shorter distance or stronger favorable ocean currents.


### 3.5. Objective function and constraints

Because CO2 is strictly proportional to fuel consumption under constant C_F, the optimization problem minimizes total estimated fuel consumption F(x) subject to hard feasibility constraints. Constraints are separated into hard (feasibility-determining) and soft (advisory diagnostic) classes in constraints.py and route_adapter.py:

- **Hard constraints (any violation renders a route infeasible):** (i) LAND_CROSSING—checked on every ≤ 5.0 NM sub-interval by testing endpoints, spherical midpoint (ray-casting point-in-polygon), and full segment-edge intersection against all Natural Earth 1:10m land polygon rings; (ii) OUT_OF_DOMAIN_BOUNDS and COORDINATE_ORDER_SUSPECTED_SWAP; (iii) NEAR_ZERO_SEGMENT (any leg ≤ 0.01 NM) and SAMPLING_SPACING_INVALID; (iv) MANDATORY_WEATHER_INVALID (missing/out-of-range wind or wave data); (v) NON_POSITIVE_SOG; and (vi) WEATHER_TIME_OUT_OF_RANGE (ETA exceeding 2024-10-14T23:00:00Z).
- **Soft constraints (recorded as diagnostics without altering feasibility or fuel fitness):** (i) WAVE_HEIGHT_EXCEEDED when any sub-interval has Hs > 2.0 m (group assumption); and (ii) EXCESSIVE_DETOUR when total route distance exceeds 1.05 × D_R01 (818.58 NM).
Following a feasibility-first ranking rule [10], RouteAdapter assigns scalar objective value f(z) as:

$$
f(z) = F(x(z))  if feasible;   else  10^6 + 1000 · n_hard + 100 · V_norm \qquad (7)
$$

where n_hard ≥ 1 is the count of hard violations and V_norm is the cumulative normalized violation severity. When early land rejection is active (early_reject_land = True in all STEP 4.5 runs), any candidate intersecting land immediately bypasses weather queries and receives n_hard = n_viol_segs (number of legs crossing land) and V_norm = n_viol_segs + 0.0001 · D_nm, eliminating flat fitness plateaus among infeasible routes while ensuring every feasible solution (f < 10^6) strictly outranks every infeasible candidate (f ≥ 10^6).


## 4. Proposed Method: Hybrid COA–RIME


### 4.1. Overall optimization framework

Figure 2 illustrates the end-to-end optimization pipeline. Static geographic masks, metocean NetCDF files, the reference route, and vessel parameters are loaded once inside RouteAdapter. A paired initial population of N = 20 candidates in [-1, 1]^10 is generated for a given seed and passed identically to COA, RIME, and Hybrid COA–RIME. Every candidate vector evaluated by an optimizer is wrapped inside CountedObjective(budget = 300), decoded into WGS84 waypoints, checked for segment-level land intersections (early rejection branch), and—if sea-clear—evaluated via dynamic time-marching to produce feasibility-first fitness f(z). Optimization terminates strictly when the cumulative evaluation counter reaches 300 FE, returning the incumbent best feasible route (or flagging failure if no feasible candidate was encountered).


![Figure 2. End-to-end weather-aware maritime route refinement framework showing paired initialization, RouteAdapter decoding, early land-rejection branch, dynamic time-marching evaluator, and strict 300 FE budget control.](figures/Fig2_optimization_framework.png)
*Figure 2. End-to-end weather-aware maritime route refinement framework showing paired initialization, RouteAdapter decoding, early land-rejection branch, dynamic time-marching evaluator, and strict 300 FE budget control.*


### 4.2. Standalone COA

Our standalone COA implementation (src/algorithms/coa.py) follows Jia et al. [11] using vector z_i ∈ [-1, 1]^10. At each iteration t (with max_iter = max(1, floor(max_FE / N)) = 15), an ambient temperature T ~ U(20, 35) and linearly decreasing step factor C_1 = 2(1 − t / max_iter) (clamped to 0.05 if t > max_iter) are computed, with X_cave = X_food = z_best (current global best). Each individual z_i generates candidate z_cand via one of three regimes:

$$
Summer resort (T > 30, r < 0.5):   z_cand = z_i + C_1 · u · (z_best − z_i),   u ~ U(0, 1)^D \qquad (8)
$$

$$
Competition (T > 30, r ≥ 0.5):     z_cand = z_i − z_k + z_best,   k ~ U_int(0, N − 1) \qquad (9)
$$

$$
Foraging (T ≤ 30, Q ≤ 2):   z_cand = z_i + C_1 u (z_best − z_i) + C_1 (v − 0.5) \qquad (10)
$$

$$
Foraging (T ≤ 30, Q > 2):   z_cand = z_i + exp(−1/Q) z_best (cos θ − sin θ),  θ ~ U(0, 2π) \qquad (11)
$$

where u, v ~ U(0, 1)^D. Candidates are clipped to [-1, 1]^10 via check_bounds(), evaluated for 1 FE, and accepted under greedy individual replacement (replacing z_i only if f(z_cand) < f(z_i)), immediately updating z_best upon improvement. Unlike Jia et al.'s original formulation where X_cave = 0.5(z_best + z_local_best) and Q depends on fitness ratio, our implementation sets X_cave = X_food = z_best and samples Q ~ U(0.5, 2.5) to avoid numerical instability when infeasible penalty values (≥ 10^6) dominate early iterations.


### 4.3. Standalone RIME

Our standalone RIME implementation (src/algorithms/rime.py) follows Su et al. [12] on the same normalized space [-1, 1]^10. At iteration t, the directional rime factor R = r_dir · cos(π t / (2 · max_iter)) with r_dir ~ U(-1, 1) and attachment coefficient E = sqrt(min(1, (t + 1) / max_iter)) are computed. First, soft-rime search updates each coordinate j ∈ {1, ..., 10} independently with probability E:

$$
z'_ij = z_best,j + R · (r_j (u_j − l_j) + l_j)   if rand < E,   else z_ij \qquad (12)
$$

Second, hard-rime puncture normalizes the population fitness f_norm,i = (f_i − f_min) / (f_max − f_min + 10^-12) and replaces coordinate j with z_best,j with probability f_norm,i:

$$
z''_ij = z_best,j   if rand < f_norm,i,   else z'_ij \qquad (13)
$$

Each candidate z''_i is then clipped to [-1, 1]^10, evaluated for 1 FE, and subjected to positive-greedy selection with immediate global-best updating. Compared with Su et al. [12], the discrete step factor in R is simplified to the continuous cosine envelope cos(π t / (2 · max_iter)), and fitness normalization uses linear min-max scaling rather than L2 normalization to preserve stability across mixed feasible/infeasible fitness scales.


### 4.4. Hybridization strategy

Direct inspection of src/algorithms/hybrid.py confirms that our hybrid COA–RIME employs a split-population sequential update per iteration with immediate shared global-best exchange under a single FE counter (Figure 3, Algorithm 1). Specifically, a shared population X of N = 20 normalized vectors is partitioned by coa_ratio = 0.5 into two fixed sub-populations: indices 0..9 (n_COA = 10) evolve via COA operators, and indices 10..19 (n_RIME = 10) evolve via RIME operators. No Q-learning or adaptive ratio control is used in this minimal hybrid.

Within each iteration t = 1, 2, ..., Phase A (COA) executes first across i = 0..9 using shared z_best as X_cave and X_food; during COA's competition stage, the peer index k is drawn from the entire shared population {0..19}, enabling cross-subpopulation structural mixing. Every improving candidate immediately updates X[i] and shared (z_best, f_best). Immediately afterward, Phase B (RIME) executes across indices 10..19 using the freshly updated shared z_best from Phase A; soft-rime search and hard-rime puncture (with fitness normalized over indices 10..19) generate 10 candidates, which are evaluated sequentially with greedy survival and immediate updates to shared (z_best, f_best).

Design hypothesis: coupling COA's multi-regime directional moves (first half of each iteration) with RIME's coordinate-wise condensation and puncture around the newly updated global best (second half) is intended to support corridor refinement—allowing COA to perturb waypoint trajectories into faster current bands while RIME selectively locks improved coordinates. We treat this strictly as a design hypothesis; because no ablation isolating individual sub-operators was run, only aggregate performance under equal 300 FE budgets is claimed. Regarding FE accounting, every evaluation—all 20 initial evaluations plus 10 COA and 10 RIME evaluations per iteration (14 full iterations × 20 = 280 search FE), including all infeasible and early-rejected routes—increments the single CountedObjective counter, terminating strictly at FE = 300.


**Algorithm 1. Split-Population Sequential Hybrid COA–RIME (Exact Implementation of hybrid.py)**
```text
Input:  CountedObjective f (budget max_FE = 300), bounds [-1, 1]^10, pop size N = 20, coa_ratio = 0.5, seed s, init_pop X_0
Output: Best solution z_best, best fitness f_best, evaluation histories (hist_FE, hist_best)
1:  Initialize RNG(s); n_COA <- round(N * coa_ratio) = 10; max_iter <- max(1, floor(max_FE / N)) = 15
2:  X <- clip(X_0, -1, 1);  fitness <- [+inf]^N
3:  for i = 0 to N - 1 do                                              // Initialization phase: 20 FE
4:      if f.fe >= max_FE then break
5:      fitness[i] <- f(X[i])                                          // Counts both feasible & infeasible FE
6:  (z_best, f_best) <- argmin_i fitness[i];  t <- 0
7:  while f.fe < max_FE do                                             // Main loop: 14 iterations = 280 FE
8:      t <- t + 1
9:      // --- Phase A: COA sub-population (indices 0 .. n_COA - 1) ---
10:     T <- U(20, 35);  C1 <- 2(1 - t / max_iter) if t <= max_iter else 0.05
11:     X_cave <- z_best;  X_food <- z_best
12:     for i = 0 to n_COA - 1 do
13:         if f.fe >= max_FE then break
14:         if T > 30 then z_cand <- SummerResort(X[i], X_cave, C1) [p<0.5] or Competition(X[i], X[U_int(0,N-1)], X_cave)
15:         else Q <- U(0.5, 2.5);  z_cand <- Foraging(X[i], X_food, C1, Q)
16:         z_cand <- clip(z_cand, -1, 1);  f_new <- f(z_cand)         // +1 FE
17:         if f_new < fitness[i] then X[i] <- z_cand; fitness[i] <- f_new
18:             if f_new < f_best then z_best <- z_cand; f_best <- f_new
19:     if f.fe >= max_FE then break
20:     // --- Phase B: RIME sub-population (indices n_COA .. N - 1) using updated z_best ---
21:     R <- U(-1, 1) * cos(pi * t / (2 * max_iter));  E <- sqrt(min(1, (t + 1) / max_iter))
22:     Z_rime <- SoftRimeSearch(X[n_COA..N-1], z_best, E, R, -1, 1)
23:     Z_rime <- HardRimePuncture(Z_rime, z_best, fitness[n_COA..N-1])
24:     for j = 0 to N - n_COA - 1 do
25:         if f.fe >= max_FE then break
26:         g <- n_COA + j;  z_cand <- clip(Z_rime[j], -1, 1);  f_new <- f(z_cand)   // +1 FE
27:         if f_new < fitness[g] then X[g] <- z_cand; fitness[g] <- f_new
28:             if f_new < f_best then z_best <- z_cand; f_best <- f_new
29: return z_best, f_best, f.history_fe, f.history_best
```


![Figure 3. Split-population sequential coordination of Hybrid COA–RIME per iteration under a unified 300 FE counter.](figures/Fig3_hybrid_coarime_mechanism.png)
*Figure 3. Split-population sequential coordination of Hybrid COA–RIME per iteration under a unified 300 FE counter.*


### 4.5. Constraint handling and route evaluation

All three optimizers invoke the identical RouteAdapter.evaluate_vector(..., early_reject_land=True) wrapper described in Section 3.5. Box constraints are enforced prior to evaluation by coordinate-wise clipping onto [-1, 1]^10. When an entire population is infeasible—a common occurrence in initial generations or throughout Scenario B—the hierarchical penalty (Eq. 7) still provides gradient-like ranking favoring candidates with fewer land-crossing legs and shorter total distance. At termination (FE = 300), post-processing inspects all logged FE records; if zero records satisfy feasible = True, the run is explicitly classified as 'No feasible route found' (fuel recorded as N/A rather than substituting a penalty or zero value). Prior to STEP 4.5 optimization, the frozen evaluator (git tag evaluator-frozen-v1) passed 8/8 automated pytest unit tests covering numerical determinism (< 10^-6), R01 baseline matching, favorable-current speed gain (62.69 h with currents vs. 64.97 h still-water), wave-threshold diagnostics, land-crossing detection, missing-weather rejection, ETA coverage checks, and output schema integrity.


## 5. Experimental Setup


### 5.1. Experimental environment and reproducibility

All experiments were executed in Python 3.14.0 (NumPy 2.5.2, Pandas 3.0.5, xarray 2026.9.0) on a Windows 11 workstation equipped with a 12th Gen Intel Core i7-12700H processor and 15.7 GB RAM, parallelized across 6 worker processes via ProcessPoolExecutor in scripts/run_step4_5_main.py. Every run uses explicit NumPy Generator seeds and writes complete per-FE JSON logs (containing normalized and decoded physical vectors, feasibility flags, hard violation codes, fuel, distance, duration, CO2, maximum Hs, and per-FE wall-clock time). Bit-exact reproducibility of the optimizer-evaluator loop was independently audited on a repeated seed-42 Hybrid control run (work/step_4_5/raw_logs/repro/repro_comparison.json, unnormalized space), confirming 300/300 identical vectors, fitness values (60.9993 t), and feasibility flags. Table 3 consolidates all experimental parameters.


**Table 3. Experimental settings, vessel parameters, and algorithm hyperparameters.**

| Category | Parameter | Value / Setting | Applies to |
| --- | --- | --- | --- |
| Problem & Space | Decision dimension / Waypoints | D = 10 (K = 5 intermediate waypoints) | All optimizers |
| Problem & Space | Geographic bounds (WGS84) | Lon ∈ [105.0, 111.0]°E; Lat ∈ [9.0, 22.0]°N | All optimizers |
| Problem & Space | Normalized optimizer space | z ∈ [-1, 1]^10 (symmetric linear scaling) | All optimizers |
| Problem & Space | Departure / Data window | 2024-10-10T00:00:00Z / 10–14 Oct 2024 (120 h) | All methods |
| Evaluator & Vessel | Sub-interval spacing / Wave fallback | Δd ≤ 5.0 NM (WGS84 Vincenty) / ≤ 30.0 NM sea cell | All methods |
| Evaluator & Vessel | Vessel STW / Power / SFOC / CF | 12.0 kn / 5,000 kW / 190 g/kWh / 3.114 tCO2/t-fuel | All methods |
| Evaluator & Vessel | Soft thresholds / Early land reject | Hs > 2.0 m; detour > 1.05 × R01 / Enabled (True) | All optimizers |
| Budget & Pop. | Population size N / Budget max_FE | N = 20 / 300 FE per run (20 init + 280 search) | COA, RIME, Hybrid |
| COA Parameters | Temperature T / Foraging Q / C1 | T ~ U(20,35); Q ~ U(0.5,2.5); C1 = 2(1 − t/15) | COA, Hybrid (X[0..9]) |
| RIME Parameters | Rime factor R / Attachment E | R = U(-1,1)cos(πt/30); E = √min(1,(t+1)/15) | RIME, Hybrid (X[10..19]) |
| Hybrid Specific | Sub-population ratio / Coupling | coa_ratio = 0.5 (10 COA + 10 RIME); sequential g_best | Hybrid COA–RIME |
| Seeds & Runs | Scenario A (Near-ref) / Scenario B (Random) | Seeds {1, 42, 100, 2024, 9999} / Seeds {1, 42} (21 runs) | COA, RIME, Hybrid |


### 5.2. Baseline methods and fairness

Hybrid COA–RIME is benchmarked against three baselines: (1) the fixed manual coastal reference route R01 (59.55 t), (2) standalone COA, and (3) standalone RIME. Strict fairness is enforced across all three optimizers: identical objective wrapper, identical early land rejection, identical normalized domain [-1, 1]^10, identical population size N = 20, identical budget of 300 FE per run, and strictly paired initial populations per seed (generated via a dedicated RNG seeded at 10,000 + seed before passing the same initial matrix X_0 to all three methods).


### 5.3. Initialization scenarios

- **Scenario A — Near-reference (informed) initialization (5 seeds × 3 algorithms = 15 runs):** Using seeds {1, 42, 100, 2024, 9999}, 50% of the initial population (10/20 individuals) is generated by adding independent Gaussian perturbations N(0, σ²) with σ = 0.3° to each coordinate of seed vector TC01 (clipped to geographic bounds), while the remaining 10/20 individuals are sampled uniformly across [105, 111]°E × [9, 22]°N before linear mapping to [-1, 1]^10. Initial feasibility is NOT guaranteed: across the 5 paired seeds, only seed 9999 contained feasible candidates in the initial 20 vectors (4/20), whereas seeds 1, 42, 100, and 2024 started with 0/20 feasible routes.
- **Scenario B — Randomized initialization (2 seeds × 3 algorithms = 6 runs):** Using seeds {1, 42}, 100% of the 20 initial vectors are sampled uniformly over the geographic bounding box and normalized to [-1, 1]^10. All 6 runs started with 0/20 feasible routes. Scenario B serves strictly as an exploratory diagnostic probe of unguided feasibility rather than a statistically powered benchmark. Together, Scenarios A and B comprise exactly 21 complete logged optimization runs.

### 5.4. Evaluation metrics

Performance is quantified using five metrics computed strictly on feasible best-of-run routes from the per-seed logs: (1) Estimated fuel consumption F (t), summarized by arithmetic mean, sample standard deviation (SD, ddof = 1), minimum, median, and maximum over feasible runs; (2) Relative reduction (%) against reference R01, defined as 100 × (F_ref − F_method) / F_ref (positive values indicate lower estimated fuel than R01; analogous pairwise comparisons against standalone COA and RIME use their respective means as denominators); (3) Feasibility success (number of runs finding at least one feasible route divided by total runs), kept strictly separate from the count of runs outperforming R01; (4) Geometric and operational metrics—geodesic distance (NM and km), voyage duration (h), estimated CO2 (t), mean SOG (kn), and mean along-track current (kn); and (5) Search behavior metrics—FE to first feasible route, total feasible evaluations out of 300 FE, improvement count, early-rejected evaluations, and wall-clock runtime (s).


### 5.5. Statistical reporting protocol

Because sample sizes are intentionally small (n = 5 in Scenario A; n = 2 in Scenario B) due to the ~50–80 min wall-clock cost per 300 FE run, we report descriptive statistics alongside individual per-seed values and abstain from claiming statistical significance via hypothesis tests. Failed runs are recorded as N/A for fuel/distance metrics—never imputed as 0 t or penalty values—and are retained in the denominator of feasibility success rates. Every sample SD explicitly specifies the number of feasible runs (n) over which it is calculated.


## 6. Results and Discussion


### 6.1. Fuel consumption under near-reference initialization (RQ1)

Table 4 and Figure 4 summarize estimated fuel consumption across all five paired seeds under Scenario A. All three metaheuristics achieved 5/5 (100%) feasibility success within 300 FE despite four of the five seeds beginning with zero feasible routes in the initial population. Across the five runs, Hybrid COA–RIME achieved the lowest mean estimated fuel consumption at 58.98 t with the smallest sample standard deviation (SD = 0.87 t, ddof = 1, n = 5; range 58.29–60.43 t), outperforming the manual reference route R01 (59.55 t) in 4/5 seeds (seeds 1, 42, 2024, and 9999; only seed 100 ended above R01 at 60.43 t).

In descriptive terms on this simplified vessel model, COA–RIME reduced mean estimated fuel consumption by 0.58 t (0.97% computed from unrounded values 59.5545 t vs. 58.9752 t; 0.57 t or 0.96% using two-decimal rounded means) relative to R01, by 1.27 t (2.10%) relative to standalone COA (60.24 ± 1.58 t, 3/5 better than R01), and by 2.37 t (3.86%) relative to standalone RIME (61.34 ± 2.55 t, 1/5 better than R01). Estimated tank-to-wake CO2 decreased proportionally from 185.45 t (R01) to 183.65 t (COA–RIME), whereas standalone COA (187.59 t) and RIME (191.02 t) averaged higher emissions than R01 due to occasional higher-detour seeds (e.g., COA S2024 at 62.60 t; RIME S42 at 64.66 t). Importantly, because one of five Hybrid seeds (S100) still exceeded R01 and the sample size is n = 5, these numbers reflect promising descriptive performance on an idealized model rather than guaranteed per-run or real-world fuel savings.


**Table 4. Estimated fuel consumption and emissions under near-reference initialization (Scenario A, 300 FE, n = 5).**

| Method | Feasible / Total | Mean fuel (t) | Sample SD (t)* | Min / Median / Max (t) | Reduction vs. R01 (%) | Mean CO2 (t) | Better than R01 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reference (R01) | Fixed | 59.55 | — | 59.55 / 59.55 / 59.55 | 0.00% | 185.45 | — |
| COA | 5/5 (100%) | 60.24 | 1.58 | 58.91 / 59.49 / 62.60 | −1.15% | 187.59 | 3/5 |
| RIME | 5/5 (100%) | 61.34 | 2.55 | 58.41 / 60.34 / 64.66 | −3.00% | 191.02 | 1/5 |
| **Hybrid COA–RIME** | **5/5 (100%)** | **58.98** | **0.87** | **58.29 / 58.88 / 60.43** | **+0.97%** | **183.65** | **4/5** |

**Sample standard deviation (ddof = 1) computed over n = 5 feasible runs per optimizer. Relative reduction is computed from unrounded means against R01 = 59.5545 t (using two-decimal rounded means 59.55 t and 58.98 t gives +0.96%, −1.16% for COA, and −3.01% for RIME). Positive percentage denotes fuel reduction below R01.*


![Figure 4. Individual-run estimated fuel consumption across the five paired Scenario A seeds (S1, S42, S100, S2024, S9999), showing sample mean ± 1 SD (ddof = 1) and the 59.55 t R01 reference line.](figures/Fig4_individual_runs_fuel.png)
*Figure 4. Individual-run estimated fuel consumption across the five paired Scenario A seeds (S1, S42, S100, S2024, S9999), showing sample mean ± 1 SD (ddof = 1) and the 59.55 t R01 reference line.*


### 6.2. Spatial analysis of refined routes (RQ1)

To avoid cherry-picking the single lowest-fuel run, representative trajectories in Figure 5 were selected using a pre-declared closest-to-mean rule among feasible Scenario A runs: COA S42 (59.49 t vs. mean 60.24 t), RIME S1 (60.34 t vs. mean 61.34 t), and Hybrid COA–RIME S2024 (58.97 t vs. mean 58.98 t). Table 5 reports exact geometric and current-driver decomposition metrics for both these representative routes and the five-seed averages.

Across the five Scenario A runs, Hybrid COA–RIME routes averaged 782.15 NM (1,448.54 km)—2.55 NM longer than R01 (779.60 NM)—yet completed the voyage 0.61 h faster (62.08 h vs. 62.69 h). Exact physical decomposition (driver_summary_informed.csv) confirms the mechanism: the extra 2.55 NM of sailed distance added +0.20 t of estimated fuel, whereas shifting waypoints along the Central Vietnam corridor (12–16°N, Figure 5b) into the stronger southward coastal current increased mean along-track favorable current from 0.436 kn (R01) to 0.600 kn (COA–RIME), raising mean SOG from 12.436 kn to 12.600 kn and saving −0.78 t of fuel, for a net reduction of −0.58 t. The representative Hybrid S2024 trajectory illustrates this trade-off clearly: despite being 5.35 NM longer than R01 (+0.42 t distance penalty), it captured a +0.646 kn mean favorable current (−1.01 t current benefit), yielding a net saving of −0.59 t (58.97 t). By contrast, standalone COA (+0.94 t distance vs. −0.25 t current) and RIME (+2.02 t distance vs. −0.23 t current) incurred larger detours without commensurate current gains. Maximum encountered wave height across all 15 feasible Scenario A routes remained mild (Hs,max ∈ [1.22, 1.41] m, zero exceedances above 2.0 m), confirming that wave avoidance did not drive route differences.


![Figure 5. Spatial comparison of reference route R01 and closest-to-mean representative routes (COA S42, RIME S1, Hybrid COA–RIME S2024) overlaid on the 2024-10-10 Copernicus Marine surface current field: (a) full Hai Phong–Cai Mep corridor; (b) zoomed Central Vietnam current-exploitation corridor.](figures/Fig5_spatial_route_comparison.png)
*Figure 5. Spatial comparison of reference route R01 and closest-to-mean representative routes (COA S42, RIME S1, Hybrid COA–RIME S2024) overlaid on the 2024-10-10 Copernicus Marine surface current field: (a) full Hai Phong–Cai Mep corridor; (b) zoomed Central Vietnam current-exploitation corridor.*


**Table 5. Geometric, duration, and current-driver decomposition metrics for representative (closest-to-mean) routes and 5-seed means (Scenario A).**

| Route / Group | Distance (NM / km) | Duration (h) | Mean SOG (kn) | Along-track curr. (kn) | Est. fuel (t) | ΔFuel dist. (t) | ΔFuel curr. (t) | Net ΔFuel (t) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 Reference | 779.60 / 1,443.8 | 62.69 | 12.436 | +0.436 | 59.55 | 0.00 | 0.00 | 0.00 |
| COA S42 (rep.) | 785.03 / 1,453.9 | 62.62 | 12.536 | +0.536 | 59.49 | +0.43 | −0.49 | −0.06 |
| RIME S1 (rep.) | 797.07 / 1,476.2 | 63.52 | 12.548 | +0.548 | 60.34 | +1.38 | −0.59 | +0.79 |
| **COA–RIME S2024 (rep.)** | **784.95 / 1,453.7** | **62.07** | **12.646** | **+0.646** | **58.97** | **+0.42** | **−1.01** | **−0.59** |
| COA (5-seed mean) | 791.42 / 1,465.7 | 63.41 | 12.481 | +0.481 | 60.24 | +0.94 | −0.25 | +0.69 |
| RIME (5-seed mean) | 805.14 / 1,491.1 | 64.57 | 12.469 | +0.469 | 61.34 | +2.02 | −0.23 | +1.79 |
| **COA–RIME (5-seed mean)** | **782.15 / 1,448.5** | **62.08** | **12.600** | **+0.600** | **58.98** | **+0.20** | **−0.78** | **−0.58** |

*Driver decomposition from work/step_4_6/analysis/driver_decomposition.csv: ΔFuel dist. isolates geodesic distance difference at still-water STW = 12.0 kn; ΔFuel curr. isolates along-track current effect relative to R01; Net ΔFuel = ΔFuel dist. + ΔFuel curr.*


### 6.3. Feasibility under randomized initialization (RQ2)

Table 6 and Figure 6 present the Scenario B randomized-initialization results, which directly bound the scope of our conclusions. Without near-reference seeding, Hybrid COA–RIME failed to discover any feasible route in either trial (0/2 runs, 0% success rate; all 300/300 evaluations in both S1 and S42 were early-rejected due to land crossings). Standalone COA and RIME each located a feasible path in Seed 1 (1/2 runs, 50% success), but only late in the budget and with severely suboptimal detours: COA S1 reached 76.24 t (1,008.35 NM, 80.25 h, first feasible at FE = 173, 9/300 feasible FE) and RIME S1 reached 70.87 t (891.21 NM, 74.60 h, first feasible at FE = 255, 31/300 feasible FE); both failed completely on Seed 42 (0/300 feasible FE).

With only two runs per algorithm, these outcomes cannot establish that COA–RIME's true random-init success rate is identically 0% or that standalone optimizers are generally superior from scratch. Rather, Figure 6b illustrates the structural reason for failure: placing five unconstrained waypoints uniformly across [105, 111]°E × [9, 22]°N —where ~50% of the domain is mainland Vietnam and Hainan—causes long chord segments between waypoints to slice directly across coastal land masses. Consequently, the empirical contribution of COA–RIME in this study is strictly scoped to corridor refinement near an existing navigable reference rather than general route generation.


**Table 6. Feasible-route discovery under randomized initialization (Scenario B, 300 FE, n = 2).**

| Method | Feasible / Total | Success rate | Failed runs | Best feasible fuel (S1 / S42) | Feasible FE (S1 / S42) |
| --- | --- | --- | --- | --- | --- |
| COA | 1/2 | 50% | 1 (S42) | 76.24 t / N/A | 9 / 0 |
| RIME | 1/2 | 50% | 1 (S42) | 70.87 t / N/A | 31 / 0 |
| Hybrid COA–RIME | 0/2 | 0% | 2 (S1, S42) | N/A / N/A | 0 / 0 |

*Failed runs are denoted N/A and excluded from fuel averaging; mean fuel is not computed for Scenario B due to n_feasible ≤ 1.*


![Figure 6. Randomized-initialization diagnostics (Scenario B): (a) run-level feasibility matrix across seeds 1 and 42; (b) lowest-penalty infeasible route produced by Hybrid COA–RIME S1 illustrating land-crossing failure across mainland Central Vietnam.](figures/Fig6_random_init_analysis.png)
*Figure 6. Randomized-initialization diagnostics (Scenario B): (a) run-level feasibility matrix across seeds 1 and 42; (b) lowest-penalty infeasible route produced by Hybrid COA–RIME S1 illustrating land-crossing failure across mainland Central Vietnam.*


### 6.4. Convergence and computational behavior

Figure 7 plots individual-run best feasible estimated fuel versus function evaluations (FE = 1..300) directly from the per-FE JSON logs. Under Scenario A (Figure 7a), first-feasible discovery occurred at mean FE = 82.4 for COA (range 1–184), 35.0 for RIME (1–56), and 46.2 for Hybrid COA–RIME (1–112). Once feasible solutions were entered, COA–RIME exhibited both more frequent progressive improvements (mean 6.8 improvements/run vs. 3.8 for COA and 4.0 for RIME) and higher diversity of distinct feasible vectors (mean 34.4 distinct feasible routes/run vs. 24.8 for COA and 22.8 for RIME), even though total feasible evaluations were slightly lower than standalone RIME (mean 70.4/300 [23.5%] vs. 78.0/300 [26.0%] for RIME and 31.6/300 [10.5%] for COA). Early land rejection intercepted 74.0%–89.5% of Scenario A evaluations and 89.7%–100% of Scenario B evaluations before weather lookup.

Across all 15 Scenario A runs, mean wall-clock runtime per 300 FE run was 3,334 s (~55.6 min) for COA, 4,212 s (~70.2 min) for RIME, and 4,048 s (~67.5 min) for Hybrid COA–RIME; COA ran faster because its higher early land-rejection rate (268.4 vs. 229.6 rejected FE/run) avoided full weather evaluation. In addition, an auxiliary comparison against unnormalized geographic runs (output/step_4_5/comparison_norm_vs_unnorm.csv) showed that symmetric [-1, 1]^10 normalization eliminated unnormalized seed-100 infeasibility for both RIME and COA–RIME (4/5 → 5/5 feasible seeds) and reduced late-stage boundary clipping (FE 101–300) to 4.4% for Hybrid COA–RIME.


![Figure 7. Individual-run best feasible estimated fuel versus function evaluations (FE = 1..300): (a) all five paired seeds per algorithm under Scenario A (near-reference); (b) the two feasible runs (COA S1 and RIME S1) under Scenario B (randomized).](figures/Fig7_convergence_fe.png)
*Figure 7. Individual-run best feasible estimated fuel versus function evaluations (FE = 1..300): (a) all five paired seeds per algorithm under Scenario A (near-reference); (b) the two feasible runs (COA S1 and RIME S1) under Scenario B (randomized).*


### 6.5. Interpretation of the hybrid behavior (RQ1, RQ2)

Synthesizing RQ1 and RQ2 reveals a clear behavioral contrast. Observed facts: (i) in Scenario A, standalone RIME generated the highest number of feasible evaluations (78.0/300) but the worst mean fuel (61.34 t) and largest dispersion (SD = 2.55 t), whereas standalone COA found fewer feasible routes (31.6/300) yet achieved better mean fuel (60.24 t); (ii) Hybrid COA–RIME combined high feasible sampling (70.4/300) with the highest count of distinct feasible vectors (34.4) and lowest mean fuel (58.98 t, SD = 0.87 t); and (iii) in Scenario B, COA–RIME failed to locate any feasible route (0/2) within 300 FE.

Design-level hypotheses (not independently proven by operator ablation): Under Scenario A, near-reference seeding places half of the initial population near the narrow navigable corridor; we hypothesize that COA's directional foraging and cross-population competition shifts candidate waypoints laterally toward stronger coastal currents, while RIME's coordinate-wise puncture immediately stabilizes promising waypoints around the shared incumbent best—preventing both COA's frequent land-crossing overshoots and RIME's premature convergence to longer feasible detours. Conversely, under Scenario B, halving each sub-population to 10 individuals within a 14-iteration budget may weaken either operator's sustained ability to escape deep multi-segment land-crossing basins when zero near-corridor seeds exist.


### 6.6. Limitations and threats to validity (RQ3)

Six substantive limitations govern the validity and scope of this case study:

- **1. Small sample size:** Five near-reference seeds and two randomized seeds provide descriptive insight only; statistical significance cannot be claimed.
- **2. Seeded initialization dependency:** Scenario A starts 50% of the population near TC01 (derived from R01); thus, comparisons against R01 measure corridor refinement rather than independent route discovery, as confirmed by the 0/2 Scenario B result.
- **3. Single departure and mild sea state:** Evaluating one historical departure (2024-10-10T00:00:00Z) yielded mild waves (Hs,max ≤ 1.42 m < 2.0 m), preventing any empirical test of severe-weather avoidance or seasonal monsoon variability.
- **4. Simplified vessel physics:** Constant STW (12.0 kn), constant power (5,000 kW), and constant SFOC (190 g/kWh) neglect wind/wave added resistance, voluntary speed reduction, propeller slip, hull fouling, and engine load curves. Estimated fuel and CO2 are model indicators, not operational figures.
- **5. Coarse waypoint and geographic modeling:** Representing a ~780 NM coastal voyage with K = 5 waypoints restricts local shoreline conformity, and Natural Earth 1:10m polygons lack bathymetry, shallow-water drafts, traffic separation schemes (TSS), and mandatory coastal safety buffers (for example, test routes can pass within ~1.2 NM of land). The framework is strictly for research and must not be used for operational navigation.
- **6. Tight evaluation budget and computational bottleneck:** Each 300 FE run required 55–70 min, with ~92% of single-evaluation runtime spent on pure-Python polygon-intersection checks; accelerating geometric collision checks (e.g., spatial R-trees or rasterized sea masks) is necessary before scaling to larger budgets, more waypoints, or multi-departure studies.

## 7. Conclusion

This case study evaluated weather-aware coastal route refinement on the Hai Phong–Cai Mep corridor using a split-population hybrid COA–RIME optimizer integrated with Natural Earth coastlines, Copernicus Marine currents, and ERA5 wind and wave data under an equal 300 FE budget. Under near-reference initialization (n = 5 paired seeds), Hybrid COA–RIME achieved the lowest mean estimated fuel consumption of 58.98 t (sample SD = 0.87 t), reducing estimated fuel by 0.58 t (0.97% unrounded; 0.96% from rounded means) relative to the 59.55 t reference route R01 and outperforming standalone COA (60.24 ± 1.58 t) and RIME (61.34 ± 2.55 t) by exploiting stronger favorable currents (+0.600 vs. +0.436 kn).

Conversely, under randomized initialization, COA–RIME found no feasible route (0/2 runs) compared with 1/2 each for COA and RIME, confirming that the present method is suited only to local corridor refinement rather than unseeded route generation. Future work will accelerate polygon checks to test larger FE budgets, more seeds, multi-departure rough-weather scenarios (Hs > 2 m), bathymetry-aware constraints, and calibrated vessel models.


## References

[1] Faber, J., Hanayama, S., Zhang, S., Pereda, P., Comer, B., Hauerhof, E., Schim van der Loeff, W., Smith, T., Zhang, Y., Kosaka, H., Adachi, M., Bonello, J.-M., Galbraith, C., Gong, Z., Hirata, K., Hummels, D., Kleijn, A., Lee, D. S., Liu, Y., Lucchesi, A., Mao, X., Muraoka, E., Osipova, L., Qian, H., Rutherford, D., Suárez de la Fuente, S., Yuan, H., Perico, C. V., Wu, L., Sun, D., Yoo, D.-H., & Xing, H. (2020). Fourth IMO GHG Study 2020 (MEPC 75/7/15). International Maritime Organization (IMO), London. https://www.imo.org
[2] Zis, T. P. V., Psaraftis, H. N., & Ding, L. (2020). Ship weather routing: A taxonomy and survey. Ocean Engineering, 213, 107697. https://doi.org/10.1016/j.oceaneng.2020.107697
[3] Psaraftis, H. N., & Kontovas, C. A. (2013). Speed models for energy-efficient maritime transportation: A taxonomy and survey. Transportation Research Part C: Emerging Technologies, 26, 331–351. https://doi.org/10.1016/j.trc.2012.09.012
[4] Bialystocki, N., & Konovessis, D. (2016). On the estimation of ship's fuel consumption and speed curve: A statistical approach. Journal of Ocean Engineering and Science, 1(2), 157–166. https://doi.org/10.1016/j.joes.2016.02.001
[5] Wang, H., Mao, W., & Eriksson, L. (2019). A Three-Dimensional Dijkstra's algorithm for multi-objective ship voyage optimization. Ocean Engineering, 186, 106131. https://doi.org/10.1016/j.oceaneng.2019.106131
[6] Zaccone, R., Ottaviani, E., Figari, M., & Altosole, M. (2018). Ship voyage optimization for safe and energy-efficient navigation: A dynamic programming approach. Ocean Engineering, 153, 215–224. https://doi.org/10.1016/j.oceaneng.2018.01.100
[7] Mannarini, G., Pinardi, N., Coppini, G., Oddo, P., & Iafrati, A. (2016). VISIR-I: small vessels – least-time nautical routes using wave forecasts. Geoscientific Model Development, 9, 1597–1625. https://doi.org/10.5194/gmd-9-1597-2016
[8] Vettor, R., & Guedes Soares, C. (2016). Development of a ship weather routing system. Ocean Engineering, 123, 1–14. https://doi.org/10.1016/j.oceaneng.2016.06.035
[9] Kuhlemann, S., & Tierney, K. (2020). A genetic algorithm for finding realistic sea routes considering the weather. Journal of Heuristics, 26, 801–825. https://doi.org/10.1007/s10732-020-09449-7
[10] Deb, K. (2000). An efficient constraint handling method for genetic algorithms. Computer Methods in Applied Mechanics and Engineering, 186(2–4), 311–338. https://doi.org/10.1016/S0045-7825(99)00389-8
[11] Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023). Crayfish optimization algorithm. Artificial Intelligence Review, 56(Suppl 2), 1919–1979. https://doi.org/10.1007/s10462-023-10567-4
[12] Su, H., Zhao, D., Heidari, A. A., Liu, L., Zhang, X., Mafarja, M., & Chen, H. (2023). RIME: A physics-based optimization. Neurocomputing, 532, 183–214. https://doi.org/10.1016/j.neucom.2023.02.010
[13] Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., Nicolas, J., Peubey, C., Radu, R., Schepers, D., Simmons, A., Soci, C., Abdalla, S., Abellan, X., Balsamo, G., Bechtold, P., Biavati, G., Bidlot, J., Bonavita, M., De Chiara, G., Dahlgren, P., Dee, D., Diamantakis, M., Dragani, R., Flemming, J., Forbes, R., Fuentes, M., Geer, A., Haimberger, L., Healy, S., Hogan, R. J., Hólm, E., Janisková, M., Keeley, S., Laloyaux, P., Lopez, P., Lupu, C., Radnoti, G., de Rosnay, P., Rozum, I., Vamborg, F., Villaume, S., & Thépaut, J.-N. (2020). The ERA5 global reanalysis. Quarterly Journal of the Royal Meteorological Society, 146(730), 1999–2049. https://doi.org/10.1002/qj.3803
[14] Lellouche, J.-M., Greiner, E., Bourdallé-Badie, R., Garric, G., Melet, A., Drévillon, M., Bricaud, C., Hamon, M., Le Galloudec, O., Regnier, C., Candela, T., Testut, C.-E., Gasparin, F., Ruggiero, G., Benkiran, M., Drillet, Y., & Le Traon, P.-Y. (2021). The Copernicus Global 1/12° Oceanic and Sea Ice GLORYS12 Reanalysis. Frontiers in Earth Science, 9, 698876. https://doi.org/10.3389/feart.2021.698876
[15] Natural Earth. (2022). 1:10m Physical Vectors – Land Polygons (Version 5.1.1). https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-land/ (accessed 23 October 2026).
[16] Vincenty, T. (1975). Direct and inverse solutions of geodesics on the ellipsoid with application of nested equations. Survey Review, 23(176), 88–93. https://doi.org/10.1179/sre.1975.23.176.88

## Appendix A. Complete Per-Seed Experimental Log Summary (21 Runs)


**Table A1. Per-seed summary of all 21 logged runs (N = 20, 300 FE, normalized [-1, 1]^10).**

| Scenario | Method | Seed | Feas. | Feas. FE | 1st Feas. FE | Fuel (t) | Dist. (NM) | Dur. (h) | Hs,max (m) | Time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A (Near-ref) | COA | 1 | Yes | 12/300 | 108 | 58.91 | 772.23 | 62.01 | 1.23 | 3258 |
| A (Near-ref) | COA | 42 | Yes | 41/300 | 30 | 59.49 | 785.03 | 62.62 | 1.23 | 3831 |
| A (Near-ref) | COA | 100 | Yes | 35/300 | 89 | 61.10 | 799.24 | 64.32 | 1.41 | 3726 |
| A (Near-ref) | COA | 2024 | Yes | 17/300 | 184 | 62.60 | 823.96 | 65.90 | 1.27 | 2707 |
| A (Near-ref) | COA | 9999 | Yes | 53/300 | 1 | 59.10 | 776.66 | 62.21 | 1.23 | 3146 |
| A (Near-ref) | COA–RIME | 1 | Yes | 60/300 | 43 | 58.31 | 774.45 | 61.38 | 1.23 | 4275 |
| A (Near-ref) | COA–RIME | 42 | Yes | 68/300 | 30 | 58.88 | 787.10 | 61.98 | 1.22 | 4348 |
| A (Near-ref) | COA–RIME | 100 | Yes | 91/300 | 45 | 60.43 | 794.47 | 63.61 | 1.23 | 4606 |
| A (Near-ref) | COA–RIME | 2024 | Yes | 64/300 | 112 | 58.97 | 784.95 | 62.07 | 1.23 | 3603 |
| A (Near-ref) | COA–RIME | 9999 | Yes | 69/300 | 1 | 58.29 | 769.79 | 61.36 | 1.23 | 3409 |
| A (Near-ref) | RIME | 1 | Yes | 91/300 | 23 | 60.34 | 797.07 | 63.52 | 1.23 | 4619 |
| A (Near-ref) | RIME | 42 | Yes | 70/300 | 51 | 64.66 | 852.91 | 68.06 | 1.23 | 4420 |
| A (Near-ref) | RIME | 100 | Yes | 104/300 | 44 | 60.05 | 783.47 | 63.21 | 1.31 | 4852 |
| A (Near-ref) | RIME | 2024 | Yes | 68/300 | 56 | 63.25 | 825.38 | 66.58 | 1.23 | 3947 |
| A (Near-ref) | RIME | 9999 | Yes | 57/300 | 1 | 58.41 | 766.85 | 61.48 | 1.23 | 3224 |
| B (Random) | COA | 1 | Yes | 9/300 | 173 | 76.24 | 1008.35 | 80.25 | 1.26 | 3127 |
| B (Random) | COA | 42 | No | 0/300 | N/A | N/A | N/A | N/A | N/A | 3603 |
| B (Random) | COA–RIME | 1 | No | 0/300 | N/A | N/A | N/A | N/A | N/A | 2684 |
| B (Random) | COA–RIME | 42 | No | 0/300 | N/A | N/A | N/A | N/A | N/A | 3991 |
| B (Random) | RIME | 1 | Yes | 31/300 | 255 | 70.87 | 891.21 | 74.60 | 1.42 | 3936 |
| B (Random) | RIME | 42 | No | 0/300 | N/A | N/A | N/A | N/A | N/A | 4424 |

*All rows extracted directly from step4/output/step_4_5/per_seed_logs/*.json. Reference route R01: 59.55 t fuel, 779.60 NM, 62.69 h, 185.45 t CO2.*
