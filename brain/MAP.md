# Map

Small pictures of the second brain, for reading on a phone. Made from `research/` and `research2/` on 2 January 2027. Every line is a link in the data, with a source in `brain.html` and in `notes/`.

Your plan puts market research after the profile report due at the end of week 6: 14 February 2027, or 21 February if week 1 starts on 11 January. Reading this sooner breaks that order.

**Colour shows evidence:** dark blue is strong, mid blue is medium, pale blue is weak, white with a dashed edge is a guess or untested, red means evidence points against, grey is a topic. A dotted line is a guess.

## The five bets

Bets 1, 3 and 5 share one risk, AI spending. Bets 2 and 4 spread it.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  f_ai("AI building<br>boom"):::medium
  bet_chips(["Bet 1: Open<br>chips, really<br>made"]):::medium
  bet_fastai(["Bet 3: Faster<br>AI on real<br>hardware"]):::medium
  bet_specs(["Bet 5: Right<br>specifications"]):::weak
  bet_power(["Bet 2: Power<br>electronics,<br>measured"]):::medium
  s_motor["Motor control<br>and test rigs"]:::guess
  bet_motors(["Bet 4: Robot<br>motors,<br>compared"]):::weak
  f_ai --- bet_chips
  f_ai --- bet_fastai
  f_ai --- bet_specs
  s_motor --- bet_motors
  bet_power --- s_motor
  bet_chips --- bet_specs
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Bet 1: open chips

What to learn, what to show, who to watch.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  bet_chips(["Bet 1: Open<br>chips, really<br>made"]):::medium
  s_verilog["Verilog and<br>cocotb testing"]:::guess
  s_formal["Formal proof<br>and Lean"]:::guess
  p_test_chip["90-day test:<br>chip"]:::guess
  p_tinytapeout["Tiny Tapeout<br>chip"]:::weak
  p_opencore["Bugs fixed in<br>open chip cores"]:::guess
  c_tenstorrent[["Tenstorrent"]]:::strong
  c_lowrisc[["lowRISC"]]:::weak
  bet_chips --- s_verilog
  bet_chips --- s_formal
  bet_chips --- c_tenstorrent
  bet_chips --- c_lowrisc
  bet_chips --- p_test_chip
  bet_chips --- p_opencore
  bet_chips --- p_tinytapeout
  p_opencore --- c_lowrisc
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Bet 2: power electronics

Predict, build, measure, publish.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  bet_power(["Bet 2: Power<br>electronics,<br>measured"]):::medium
  s_power_elec["Power<br>electronics"]:::guess
  s_measure["Careful<br>measurement"]:::guess
  p_test_converter["90-day test:<br>converter"]:::guess
  p_magnet["MagNet<br>modelling<br>challenge"]:::weak
  t_C4["Grid-forming<br>batteries"]:::strong
  c_amperesand[["Amperesand"]]:::medium
  bet_power --- s_power_elec
  bet_power --- s_measure
  bet_power --- c_amperesand
  bet_power --- p_test_converter
  bet_power --- p_magnet
  p_test_converter --- p_magnet
  bet_power --- t_C4
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Bet 3: faster AI

Best success stories, most crowded.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  bet_fastai(["Bet 3: Faster<br>AI on real<br>hardware"]):::medium
  s_lowlevel["Python, C++ and<br>how chips work"]:::guess
  p_nanogpt["nanoGPT speed<br>record"]:::medium
  h_jordan(["Keller Jordan"]):::weak
  c_openai[["OpenAI"]]:::weak
  g_aikernels["AI writes fast<br>GPU code"]:::medium
  c_tenstorrent[["Tenstorrent"]]:::strong
  bet_fastai --- s_lowlevel
  bet_fastai --- c_tenstorrent
  bet_fastai --- p_nanogpt
  bet_fastai --- g_aikernels
  p_nanogpt --- h_jordan
  h_jordan --- c_openai
  bet_fastai --- h_jordan
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Bet 4: robot motors

The thinnest evidence.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  bet_motors(["Bet 4: Robot<br>motors,<br>compared"]):::weak
  s_motor["Motor control<br>and test rigs"]:::guess
  p_motortable["Public motor<br>test table"]:::guess
  h_katz(["Ben Katz"]):::weak
  c_mjbots[["mjbots"]]:::weak
  bet_power(["Bet 2: Power<br>electronics,<br>measured"]):::medium
  bet_motors --- s_motor
  s_motor --- bet_power
  bet_motors --- c_mjbots
  bet_motors --- p_motortable
  bet_motors --- h_katz
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Bet 5: right specifications

Close to being disproved.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  bet_specs(["Bet 5: Right<br>specifications"]):::weak
  s_formal["Formal proof<br>and Lean"]:::guess
  g_aiproofs["AI proves code<br>cheaply"]:::strong
  g_aispecs["AI writes<br>specifications<br>too"]:::medium
  p_specfix["Fixes to public<br>specifications"]:::guess
  c_normal[["Normal<br>Computing"]]:::weak
  t_A6["Proof used on<br>real software"]:::medium
  bet_specs --- s_formal
  bet_specs --- c_normal
  bet_specs --- p_specfix
  bet_specs --- g_aiproofs
  s_formal --- g_aiproofs
  bet_specs --- g_aispecs
  bet_specs --- t_A6
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef weak fill:#cce3fd,stroke:#2370cd,color:#111
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## Getting noticed

Routes with the best evidence. Nothing is proven to cause success.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  f_proof("Getting noticed"):::topic
  p_supervised["Research with a<br>supervisor"]:::strong
  p_placement["Paid placement"]:::medium
  p_opensource["Steady work on<br>one open<br>project"]:::medium
  g_topcoauthor["Working with a<br>top scientist<br>helps"]:::strong
  g_oss12["Who becomes a<br>core<br>contributor"]:::strong
  g_beginners["The first<br>experience is<br>the hard part"]:::medium
  g_survivor["Only winners<br>were studied"]:::strong
  f_proof --- p_opensource
  f_proof --- p_supervised
  f_proof --- p_placement
  p_opensource --- g_oss12
  p_supervised --- g_topcoauthor
  p_placement --- g_beginners
  f_proof --- g_survivor
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef topic fill:#e4e4e4,stroke:#777,color:#111
```

## Where AI money reaches

The first four lean on it heavily, the last two in part. If cloud firms cut spending, the first four fall together.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  f_ai("AI building<br>boom"):::medium
  f_chips("Chip packaging<br>and chip<br>equipment"):::medium
  f_photonics("Photonics and<br>optical links"):::medium
  f_boards("Circuit boards"):::medium
  f_dctrades("Data-centre<br>trades"):::medium
  f_grid("Power grid"):::medium
  f_storage("Energy storage"):::medium
  f_ai --- f_chips
  f_ai --- f_photonics
  f_ai --- f_boards
  f_ai --- f_dctrades
  f_ai --- f_storage
  f_ai --- f_grid
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
```

## Who gets in

Why defence and space were dropped.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  g_usperson["Most US adverts<br>here need US<br>status"]:::strong
  f_defence("Defence<br>electronics and<br>drones"):::medium
  f_space("Space launch<br>and satellites"):::medium
  c_muon_space[["Muon Space"]]:::strong
  c_true_anomaly[["True Anomaly"]]:::strong
  c_chaos_industries[["CHAOS<br>Industries"]]:::strong
  g_usperson --- f_defence
  g_usperson --- f_space
  f_space --- c_muon_space
  g_usperson --- c_muon_space
  f_defence --- c_chaos_industries
  g_usperson --- c_chaos_industries
  f_space --- c_true_anomaly
  g_usperson --- c_true_anomaly
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
```

## Patterns in the trends

The report's own guesses, so the lines are dotted.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  x_trust["Pattern: trust<br>rebuilt with<br>delay"]:::guess
  t_A4["Software waits<br>to update"]:::medium
  t_A5["Open source<br>shuts its door"]:::medium
  t_F1["Exams leave the<br>home"]:::medium
  x_gatekeeper["Pattern: rules<br>move to<br>gatekeepers"]:::guess
  t_F2["Age as a phone<br>setting"]:::strong
  t_D3["Platforms pay<br>for scams"]:::medium
  t_F4["Ticket resale<br>price caps"]:::medium
  x_gatekeeper -.- t_F2
  x_gatekeeper -.- t_D3
  x_gatekeeper -.- t_F4
  x_trust -.- t_A4
  x_trust -.- t_A5
  x_trust -.- t_F1
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3
```

## What predicts anything

Most popular signals do not.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%
flowchart LR
  f_forecast("What predicts<br>anything"):::topic
  g_fastgrowers["Fast-growing<br>countries stay<br>fast"]:::strong
  g_yieldcurve["US yield curve"]:::medium
  g_crashwarning["Industry boom<br>as crash<br>warning"]:::medium
  g_sharepatterns["Famous share<br>patterns"]:::against
  g_congress["Copying<br>Congress"]:::against
  g_investboom["Investment boom<br>as a growth<br>sign"]:::against
  f_forecast --- g_fastgrowers
  f_forecast --- g_yieldcurve
  f_forecast --- g_crashwarning
  f_forecast --- g_sharepatterns
  f_forecast --- g_congress
  f_forecast --- g_investboom
  classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff
  classDef medium fill:#1b64be,stroke:#1b64be,color:#fff
  classDef against fill:#b3282a,stroke:#b3282a,color:#fff
  classDef topic fill:#e4e4e4,stroke:#777,color:#111
```
