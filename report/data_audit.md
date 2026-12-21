## Day 1 试采记录

| event_id | market_id | Yes token | 最早可核验结果公开 | 最终标签可得 | 目标报价覆盖 | 状态与原因 |
|---|---|---|---|---|---|---|
| 2890 | 待从市场对象读取 | 28182404005967940652495463228537840901055649726248190462854914416579180110833 | — | — | Step 1.4 返回 0 条价格记录，无法核验目标时刻的报价 | 暂不纳入分析，本次查询未取得可用报价 |

reveal_ts 取证规则：只接受可核查来源（市场结算公告时间 / 官方赛果发布时刻 / 权威媒体首发时间），逐行写来源链接；事件类别优先体育赛果、选举、经济数据；结果时间模糊的表态类事件先绕开。家长至少抽查 20% 的 reveal_ts。

## Step 2.3 · 6 月采集批次

登记区间为 2026-06-01 至 2026-06-30 UTC。实际请求区间一致，按 ID 升序抽取前六页，每页 20 个事件，按父事件 endDate 初筛。120 个不同父事件，2,378 个合约。体育含竞技结果、参赛和奖项，选举含初选和晋级。每个候选按 market_id 文本升序取首个 Yes/No 合约，按 outcomes 顺序匹配 token。下表记录 Step 3 核验结果。

下载成功 59，空历史 0，请求失败 0，类别剔除 61。Day 1 的 2890 单独保留，不参与本批统计。

数据来自 [Polymarket 历史接口](https://docs.polymarket.com/market-data/prices-order-books)，interval=max，bucket_seconds=43200。缓存为 data/raw/history_加完整 token 再加 .json。t 为 Unix 秒，p 为价格。题目链接用于核对规则。


# Step 3 · 合约审核明细

**时点局限**　表中取目前查到的结果报道、官方公告或赛报终场时间，无法保证全网最早。仅有链上公告时，公开时刻按协议的市场结算公告口径记录，与标签同刻。这是现实结果公开时间的上界，会使目标时刻偏晚。隔离行的时间和价格仅供排查。事件 90330 另见[参选变化报道](https://apnews.com/article/77de1431a60d9b4d7d822eb60de7ec9a)。不把退选自动作为最终结算。各时间均以本次证据为准。

**取价**　目标为公开时间减 7 天，在目标前 48 小时至目标（含两端）取最新价。选取失败不补值。下表报价顺序为实际 UTC 时间、价格及全历史条数。四条无覆盖涉及市场 643606、643662、643718、643774。

**Step 3.3 分界试算**　沿用手册示例 2026-06-15T00:00:00Z，尚未正式指定。主表训练 34（Yes 10），测试 14，跨界 3。外部证据子表训练 20（Yes 6），测试 6，跨界 2。研究月份只约束父事件计划结束日期。正式冻结前需按协议完成独立人工抽查，主表至少 11 条。尚未进行该项抽查。

snapshot.csv SHA-256（按下载文件字节计算） `4f92781a110280b6336d510c222f54e5241ef1920d079981652bf984b9c7892f`


| event_id | market_id | Yes token | 最早可核验结果公开 | 最终标签可得 | 目标报价覆盖 | 状态与原因 | 合约问题 |
|---|---|---|---|---|---|---|---|
| 19722 | 525570 | 12649865054880918951008326985557906296414149430425046312729239464204605911571 | 2025-06-16T02:14:05Z | 2025-06-16T02:14:05Z | 目标时间 2025-06-09T02:14:05Z，实际报价时间 2025-06-09T00:00:00Z，价格0.241 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Scottie Scheffler win The 2025 U.S. Open?](https://polymarket.com/event/2025-us-open-golf-winner) |
| 27829 | 553824 | 79397003434468715775480922117285203652110865791390656395657957066470661722480 | 2026-06-15T02:57:00Z | 2026-06-15T04:59:18Z | 目标时间 2026-06-08T02:57:00Z，实际报价时间 2026-06-08T00:00:00Z，价格0.365 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the Carolina Hurricanes win the 2026 NHL Stanley Cup?](https://polymarket.com/event/2026-nhl-stanley-cup-champion) |
| 32754 | 564161 | 73768610008619570600930429495180540710817177537162503586781057110775077618432 | 2026-05-17T23:43:28Z | 2026-05-18T04:45:38Z | 目标时间 2026-05-10T23:43:28Z，实际报价时间 2026-05-10T12:00:00Z，价格0.008 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Nikola Jokic win the 2025–2026 NBA MVP?](https://polymarket.com/event/nba-mvp-694) |
| 32755 | 564194 | 26510384225806040730267502985578081313836463589753281281933174278980674429194 | 2026-05-26T02:33:00Z | 2026-05-26T04:55:56Z | 目标时间 2026-05-19T02:33:00Z，实际报价时间 2026-05-19T00:00:00Z，价格0.295 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the Cleveland Cavaliers win the NBA Eastern Conference Finals?](https://polymarket.com/event/nba-playoffs-eastern-conference-champion) |
| 32756 | 564210 | 105874436620923713168019020245858616944322383958692280683224180064376992665538 | 2026-05-31T02:50:00Z | 2026-05-31T15:52:14Z | 目标时间 2026-05-24T02:50:00Z，实际报价时间 2026-05-24T00:00:00Z，价格0.775 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the Oklahoma City Thunder win the NBA Western Conference Finals?](https://polymarket.com/event/nba-playoffs-western-conference-champion) |
| 34584 | 569356 | 111233749945390693132335511891715724694881884819987764738034083584495542889312 | 2026-06-24T18:36:49Z | 2026-06-24T18:36:49Z | 目标时间 2026-06-17T18:36:49Z，实际报价时间 2026-06-17T12:00:00Z，价格0.0005 | 隔离：首轮淘汰可能远早于结算，缺首轮时间，无重复时间戳，暂不纳入 | [Will Vicky Dávila win the 2026 Colombian presidential election?](https://polymarket.com/event/colombia-presidential-election) |
| 36659 | 574236 | 3399005326207826848275252434438507229208739579340158557175751450792101046980 | 2026-05-02T13:35:54Z | 2026-05-02T17:43:46Z | 目标时间 2026-04-25T13:35:54Z，实际报价时间 2026-04-25T12:00:00Z，价格0.085 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Wrexham be promoted to the EPL?](https://polymarket.com/event/will-wrexham-be-promoted-to-the-epl) |
| 45018 | 599323 | 51273396751548994017117054764897754414228591289652072971120018616721173971444 | 2026-06-10T01:23:00Z | 2026-06-10T03:32:25Z | 目标时间 2026-06-03T01:23:00Z，实际报价时间 2026-06-03T00:00:00Z，价格0.961 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Graham Platner be the Democratic nominee for Senate in Maine?](https://polymarket.com/event/maine-democratic-senate-primary-winner) |
| 45021 | 599354 | 56458125489755148756983070575884285785306433056136202728957154557809707541174 | 2026-06-10T03:02:31Z | 2026-06-10T03:02:31Z | 目标时间 2026-06-03T03:02:31Z，实际报价时间 2026-06-03T00:00:00Z，价格0.978 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Lindsey Graham be the Republican nominee for Senate in South Carolina?](https://polymarket.com/event/south-carolina-republican-senate-primary-winner) |
| 57111 | 629030 | 21099887182068653164347641846316470453763034851874063977340528628016776716246 | 2026-11-06T00:05:22Z | 2026-11-06T00:05:22Z | 目标时间 2026-10-30T00:05:22Z，实际报价时间 2026-10-30T00:00:00Z，价格0.595 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Karen Bass win the 2026 Los Angeles mayoral election?](https://polymarket.com/event/los-angeles-mayoral-election-117) |
| 57120 | 629090 | 29330451265569556618597911172486578153267423243580495525550015769184879579797 | 2026-05-02T02:14:00Z | 2026-05-02T04:35:46Z | 目标时间 2026-04-25T02:14:00Z，实际报价时间 2026-04-25T00:00:00Z，价格0.026 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the Boston Bruins win the Eastern Conference?](https://polymarket.com/event/nhl-eastern-conference-champion-198) |
| 57123 | 629109 | 24806487487176103295955810934207490097891702474184765768081455405322329488331 | 2026-05-02T05:01:00Z | 2026-05-02T07:07:44Z | 目标时间 2026-04-25T05:01:00Z，实际报价时间 2026-04-25T00:00:00Z，价格0.069 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the Utah Mammoth win the Western Conference?](https://polymarket.com/event/nhl-western-conference-champion-865) |
| 63292 | 643550 | 10594182643196999079483105394467477402290985797401351607549038449003248552696 | 2026-04-20T22:24:14Z | 2026-04-21T01:18:46Z | 目标时间 2026-04-13T22:24:14Z，实际报价时间 2026-04-13T12:00:00Z，价格0.992 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Victor Wembanyama win the 2025–2026 NBA Defensive Player of the Year?](https://polymarket.com/event/nba-2025-26-defensive-player-of-the-year) |
| 63293 | 643606 | 84009394111314874316140152291323207692053726947707793012553568605128422549602 | 2026-04-19T22:32:00Z | 2026-04-20T03:19:08Z | 目标时间 2026-04-12T22:32:00Z，实际报价时间 —，价格 — | 剔除 · 48小时内无有效报价，无重复时间戳 | [Will DeAndre Hunter win the 2025–2026 NBA Sixth Man of the Year?](https://polymarket.com/event/nba-2025-26-sixth-man-of-the-year) |
| 63294 | 643662 | 105177388789502602197872698612605724938855302986974465692626447592127707757180 | 2026-04-19T22:34:00Z | 2026-04-20T03:42:36Z | 目标时间 2026-04-12T22:34:00Z，实际报价时间 —，价格 — | 剔除 · 48小时内无有效报价，无重复时间戳 | [Will Amen Thompson win the 2025–2026 NBA Most Improved Player?](https://polymarket.com/event/nba-2025-26-most-improved-player) |
| 63295 | 643718 | 56815599979495096088538722509796982976518584920375526892754141624151168604088 | 2026-04-21T22:23:00Z | 2026-04-22T00:44:54Z | 目标时间 2026-04-14T22:23:00Z，实际报价时间 —，价格 — | 剔除 · 48小时内无有效报价，无重复时间戳 | [Will Anthony Edwards win the 2025–2026 NBA Clutch Player of the Year?](https://polymarket.com/event/nba-2025-26-clutch-player-of-the-year) |
| 63296 | 643774 | 12801640119955341818754697154008417282134236952818699405496694316773436323107 | 2026-04-20T00:00:00Z | 2026-04-20T03:55:42Z | 目标时间 2026-04-13T00:00:00Z，实际报价时间 —，价格 — | 剔除 · 48小时内无有效报价，无重复时间戳 | [Will Jamahl Mosley win the 2025–2026 NBA Coach of the Year?](https://polymarket.com/event/nba-2025-26-coach-of-the-year) |
| 63638 | 645004 | 67931473783882796579695757137800732484075446095491148050137804958396843950024 | 2025-12-07T04:04:19Z | 2025-12-07T04:04:19Z | 目标时间 2025-11-30T04:04:19Z，实际报价时间 2025-11-30T00:00:00Z，价格0.5 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will any U.S. soccer team win the treble in the 2025 season?](https://polymarket.com/event/will-any-us-soccer-team-win-the-treble-in-the-2025-season) |
| 63699 | 645258 | 21394167357500603181212502140196073893065181333116203326786981629369696532523 | 2026-06-11T23:35:00Z | 2026-06-12T02:00:03Z | 目标时间 2026-06-04T23:35:00Z，实际报价时间 2026-06-04T12:00:00Z，价格0.6165 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Connor McDavid win the 2025–2026 NHL Hart Memorial Trophy?](https://polymarket.com/event/nhl-2025-26-hart-memorial-trophy) |
| 63700 | 645397 | 55457548369078898617454176217243901449547779855636228877953452307715739191720 | 2026-05-13T17:44:13Z | 2026-05-13T21:19:48Z | 目标时间 2026-05-06T17:44:13Z，实际报价时间 2026-05-06T12:00:00Z，价格0.9855 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Matthew Schaefer win the 2025–2026 NHL Calder Memorial Trophy?](https://polymarket.com/event/nhl-2025-26-calder-memorial-trophy) |
| 63701 | 645499 | 54934942159259834318869898868803692403799092452563112946418252201837041504607 | 2026-05-06T16:01:14Z | 2026-05-06T18:39:01Z | 目标时间 2026-04-29T16:01:14Z，实际报价时间 2026-04-29T12:00:00Z，价格0.2235 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Sam Reinhart win the 2025–2026 NHL Frank J. Selke Trophy?](https://polymarket.com/event/nhl-2025-26-frank-j-selke-trophy) |
| 63702 | 645556 | 20681903593176300853018004050807807618763933115207410560632006543211526890174 | 2026-05-01T16:00:00Z | 2026-05-01T18:16:38Z | 目标时间 2026-04-24T16:00:00Z，实际报价时间 2026-04-24T12:00:00Z，价格0.0005 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Andre Tourigny win the 2025–2026 NHL Jack Adams Award?](https://polymarket.com/event/nhl-2025-26-jack-adams-award) |
| 63703 | 645609 | 94282771322548135295116064303153310090090900045760019436884411170977004406515 | 2026-06-02T15:25:00Z | 2026-06-02T19:46:39Z | 目标时间 2026-05-26T15:25:00Z，实际报价时间 2026-05-26T12:00:00Z，价格0.081 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Cale Makar win the 2025–2026 NHL James Norris Memorial Trophy?](https://polymarket.com/event/nhl-2025-26-james-norris-memorial-trophy) |
| 63704 | 645699 | 74189973314185560578616061992749799035786470954029523820217852738349602931757 | 2026-04-17T05:56:00Z | 2026-04-17T07:44:54Z | 目标时间 2026-04-10T05:56:00Z，实际报价时间 2026-04-09T12:00:00Z，价格0.0005 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Leon Draisaitl win the 2025–2026 NHL Maurice 'Rocket' Richard Trophy?](https://polymarket.com/event/nhl-2025-26-rocket-richard-trophy) |
| 63705 | 645801 | 61017614308416531857080412182692635151877179471885666591436468145034747510377 | 2026-04-29T16:00:00Z | 2026-04-29T20:00:52Z | 目标时间 2026-04-22T16:00:00Z，实际报价时间 2026-04-22T12:00:00Z，价格0.0005 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Connor Hellebuyck win the 2025–2026 NHL Vezina Trophy?](https://polymarket.com/event/nhl-2025-26-vezina-trophy) |
| 79162 | 677197 | 104934995067031886882207826840326084931034838841196650570535550110411647724154 | 2026-06-16T07:49:36Z | 2026-06-16T07:49:36Z | 目标时间 2026-06-09T07:49:36Z，实际报价时间 2026-06-09T00:00:00Z，价格0.9755 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Hakeem Jeffries win the 2026 New York 8th District Democratic Primary?](https://polymarket.com/event/ny-8-democratic-primary-winner) |
| 79973 | 678929 | 22722140325895252008881018982078677032976059664658234256718533386059691162042 | 2026-06-04T01:16:00Z | 2026-06-04T05:59:31Z | 目标时间 2026-05-28T01:16:00Z，实际报价时间 2026-05-28T00:00:00Z，价格0.165 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Oh Se-hoon win the 2026 Seoul Mayoral Election](https://polymarket.com/event/2026-seoul-mayoral-election-winner) |
| 79988 | 679152 | 42593696373134947820445084242022938461483228687461883939212104206936185186938 | 2026-06-04T02:47:00Z | 2026-06-04T02:59:01Z | 目标时间 2026-05-28T02:47:00Z，实际报价时间 2026-05-28T00:00:00Z，价格0.225 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Park Heong-joon win the 2026 Busan Mayoral Election?](https://polymarket.com/event/2026-busan-mayoral-election-winner) |
| 80018 | 679364 | 85445114957607251113141270310368033365579313848664799316392391081375024854023 | 2026-06-03T04:21:02Z | 2026-06-03T04:21:02Z | 目标时间 2026-05-27T04:21:02Z，实际报价时间 2026-05-27T00:00:00Z，价格0.0005 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Chris Henry be the Democratic nominee for Senate in Iowa?](https://polymarket.com/event/iowa-democratic-senate-primary-winner) |
| 80020 | 679397 | 22673926112184115628370249563944902576643537644639830837695341694998251417757 | 2026-06-03T03:40:19Z | 2026-06-03T03:40:19Z | 目标时间 2026-05-27T03:40:19Z，实际报价时间 2026-05-27T00:00:00Z，价格0.0015 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will John Berman be the Republican nominee for Senate in Iowa?](https://polymarket.com/event/iowa-republican-senate-primary-winner) |
| 80029 | 679490 | 83762464110624827440268992988842010094748466213596798293607699467308153505788 | 2026-06-04T02:55:10Z | 2026-06-04T02:55:10Z | 目标时间 2026-05-28T02:55:10Z，实际报价时间 2026-05-28T00:00:00Z，价格0.0015 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Kim Dong-yeon win the 2026 Gyeonggi Province Gubernatorial Election?](https://polymarket.com/event/2026-gyeonggi-province-gubernatorial-election-winner) |
| 80037 | 679583 | 48714878742478150158250551677796960499441604349676131777687291362760275604844 | 2026-07-01T01:36:00Z | 2026-07-01T03:41:32Z | 目标时间 2026-06-24T01:36:00Z，实际报价时间 2026-06-24T00:00:00Z，价格0.8385 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will John Hickenlooper be the Democratic nominee for Senate in Colorado?](https://polymarket.com/event/colorado-democratic-senate-primary-winner) |
| 80038 | 679605 | 94509910138943869809873673971389505329720901050311969936848691724918864463020 | 2026-07-01T03:10:10Z | 2026-07-01T03:10:10Z | 目标时间 2026-06-24T03:10:10Z，实际报价时间 2026-06-24T00:00:00Z，价格0.0095 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Dathan Jones be the Republican nominee for Senate in Colorado?](https://polymarket.com/event/colorado-republican-senate-primary-winner) |
| 80854 | 681244 | 52990352033385381791144161488851676746460122106707763692302134140206937195780 | 2026-06-24T03:54:19Z | 2026-06-24T03:54:19Z | 目标时间 2026-06-17T03:54:19Z，实际报价时间 2026-06-17T00:00:00Z，价格0.9745 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Kathy Hochul win the 2026 New York Democratic Gubernatorial Primary?](https://polymarket.com/event/new-york-democratic-governor-primary-winner) |
| 83206 | 686250 | 15762401126808194279782856924074777490362137090371190587292182868205709077413 | 2026-03-07T00:23:00Z | 2026-03-07T06:52:19Z | 目标时间 2026-02-28T00:23:00Z，实际报价时间 2026-02-28T00:00:00Z，价格0.975 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Jayson Tatum play a game this season?](https://polymarket.com/event/will-jayson-tatum-play-a-game-this-season) |
| 83686 | 687171 | 112466316253135811012111213668682806272891231676469404285933003650080963165020 | 2026-06-04T05:28:45Z | 2026-06-04T05:28:45Z | 目标时间 2026-05-28T05:28:45Z，实际报价时间 2026-05-28T00:00:00Z，价格0.045 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Yoo Jeong-bok win the 2026 Incheon mayoral election?](https://polymarket.com/event/incheon-mayoral-election-winner) |
| 83707 | 687271 | 101825906715955807021353451360690504281168668774207556772950003949476652720924 | 2026-06-04T04:28:16Z | 2026-06-04T04:28:16Z | 目标时间 2026-05-28T04:28:16Z，实际报价时间 2026-05-28T00:00:00Z，价格0.1595 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Kim Tae-heum win the 2026 Chungcheongnam Province gubernatorial election?](https://polymarket.com/event/chungcheongnam-province-governor-election-winner) |
| 83713 | 687301 | 14531760022791628194978791155419134598832890346626071617900783609269336551001 | 2026-06-04T02:52:12Z | 2026-06-04T02:52:12Z | 目标时间 2026-05-28T02:52:12Z，实际报价时间 2026-05-28T00:00:00Z，价格0.0775 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Kim Young-hwan win the 2026 Chungcheongbuk Province gubernatorial election?](https://polymarket.com/event/chungcheongbuk-province-governor-election-winner) |
| 83730 | 687424 | 2980904883599652826602645381294742922476754820505374946621784678629157691361 | 2026-06-04T04:26:12Z | 2026-06-04T04:26:12Z | 目标时间 2026-05-28T04:26:12Z，实际报价时间 2026-05-28T00:00:00Z，价格0.0895 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Kim Jin-tae win the 2026 Gangwon Province gubernatorial election?](https://polymarket.com/event/gangwon-province-governor-election-winner) |
| 86929 | 695082 | 24041530577943873695641575585805736932115915267053261450463708482052797893890 | 2026-06-24T02:08:00Z | 2026-06-24T04:29:47Z | 目标时间 2026-06-17T02:08:00Z，实际报价时间 2026-06-17T00:00:00Z，价格0.64 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Micah Lasher be the democratic nominee for NY-12?](https://polymarket.com/event/who-will-be-the-democratic-nominee-for-ny-12) |
| 89386 | 700763 | 54934747590252637060269986940902389284186543955045413571053677713961238123284 | 2026-06-10T01:55:54Z | 2026-06-10T01:55:54Z | 目标时间 2026-06-03T01:55:54Z，实际报价时间 2026-06-03T00:00:00Z，价格0.0005 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Cole Bettles receive the most votes in the CA-11 primary?](https://polymarket.com/event/who-will-place-first-in-the-primary-for-nancy-pelosis-congressional-seat-ca-11) |
| 90292 | 703731 | 64261011052079214568277235594350435392099854055399321109787698395203196748469 | 2026-06-18T18:50:38Z | 2026-06-18T21:47:28Z | 目标时间 2026-06-11T18:50:38Z，实际报价时间 2026-06-11T12:00:00Z，价格0.79 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Janeese Lewis George win the 2026 Democratic D.C. Mayoral Primary?](https://polymarket.com/event/who-will-win-the-2026-democratic-dc-mayoral-primary) |
| 90302 | 703772 | 100068366145970669648200201248745638351885690965016310544038593366896768730840 | 2026-06-24T01:27:00Z | 2026-06-24T03:56:16Z | 目标时间 2026-06-17T01:27:00Z，实际报价时间 2026-06-17T00:00:00Z，价格0.195 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Antonio Reynoso be the Democratic nominee for NY-07?](https://polymarket.com/event/ny-07-democratic-primary-winner) |
| 90312 | 703845 | 34066027232437562187211710963854846369294637725194506543278097225404934537013 | 2026-06-24T01:10:00Z | 2026-06-24T03:54:22Z | 目标时间 2026-06-17T01:10:00Z，实际报价时间 2026-06-17T00:00:00Z，价格0.9805 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Brad Lander be the Democratic nominee for NY-10?](https://polymarket.com/event/ny-10-democratic-primary-winner) |
| 90313 | 703866 | 21643766670745890041774612770423623187064724183163772091895882511576388491570 | 2026-06-24T03:55:35Z | 2026-06-24T03:55:35Z | 目标时间 2026-06-17T03:55:35Z，实际报价时间 2026-06-17T00:00:00Z，价格0.9695 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Ritchie Torres be the Democratic nominee for NY-15?](https://polymarket.com/event/ny-15-democratic-primary-winner) |
| 90318 | 703888 | 41628744409737886809583929395709797741578044836963629551972391969243029944953 | 2026-06-24T01:58:00Z | 2026-06-24T03:59:14Z | 目标时间 2026-06-17T01:58:00Z，实际报价时间 2026-06-17T00:00:00Z，价格0.775 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Cait Conley be the Democratic nominee for NY-17?](https://polymarket.com/event/who-will-be-the-democratic-nominee-for-ny-17) |
| 90330 | 703946 | 88727048807393595924799687754504826264096307597892363376520520766797250585163 | 2026-06-19T14:16:23Z | 2026-06-19T14:16:23Z | 目标时间 2026-06-12T14:16:23Z，实际报价时间 2026-06-12T12:00:00Z，价格0.0005 | 隔离：候选资格变化时间需另证，无重复时间戳，暂不纳入 | [Will Jared Golden be the Democratic nominee for ME-02?](https://polymarket.com/event/who-will-be-the-democratic-nominee-for-me-02) |
| 90335 | 703986 | 55923480458701788433001452933542384065270094372005393955902466090605091491258 | 2026-06-04T02:47:00Z | 2026-06-04T03:30:04Z | 目标时间 2026-05-28T02:47:00Z，实际报价时间 2026-05-28T00:00:00Z，价格0.0225 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will the People Power Party (PPP) win the 2026 South Korean local elections?](https://polymarket.com/event/2026-south-korean-local-elections-party-winner) |
| 90345 | 704025 | 65484600594066623537837703095768073979906876992089822929084387595718833106901 | 2026-07-01T01:40:00Z | 2026-07-01T03:41:32Z | 目标时间 2026-06-24T01:40:00Z，实际报价时间 2026-06-24T00:00:00Z，价格0.055 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Shannon Bird be the Democratic nominee for CO-08?](https://polymarket.com/event/co-08-democratic-primary-winner) |
| 90367 | 704139 | 74458744948655408763401331036374743098427665113211643091798128087592194997030 | 2026-08-05T02:09:00Z | 2026-08-05T02:09:00Z | 目标时间 2026-07-29T02:09:00Z，实际报价时间 2026-07-29T00:00:00Z，价格0.014 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will James Osyf be the Democratic nominee for VA-02?](https://polymarket.com/event/va-02-democratic-primary-winner) |
| 90402 | 704280 | 72548626523736472457326961446257598465068713097216042137859430107646060867095 | 2026-06-24T05:01:10Z | 2026-06-24T05:01:10Z | 目标时间 2026-06-17T05:01:10Z，实际报价时间 2026-06-17T00:00:00Z，价格0.865 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Ben McAdams be the Democratic nominee for UT-01?](https://polymarket.com/event/ut-01-democratic-primary-winner) |
| 91177 | 705984 | 108522248580073857229312725785013666610543459613564465170053636397964538500084 | 2026-06-10T05:29:18Z | 2026-06-10T05:29:18Z | 目标时间 2026-06-03T05:29:18Z，实际报价时间 2026-06-03T00:00:00Z，价格0.5 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Randy Villegas advance from the CA-22 Primary?](https://polymarket.com/event/ca-22-primary-winners) |
| 91223 | 706155 | 60224436595883722143099766761973360125749630823416168123271899447002970690116 | 2026-06-03T02:29:07Z | 2026-06-03T02:29:07Z | 目标时间 2026-05-27T02:29:07Z，实际报价时间 2026-05-27T00:00:00Z，价格0.989 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Cory Booker be the Democratic nominee for Senate in New Jersey?](https://polymarket.com/event/new-jersey-democratic-senate-primary-winner) |
| 91333 | 708764 | 76301318282710068580865993981620256698727241372007922364537939320671427617117 | 2026-08-05T02:03:48Z | 2026-08-05T02:03:48Z | 目标时间 2026-07-29T02:03:48Z，实际报价时间 2026-07-29T00:00:00Z，价格0.0015 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Bryce Reeves be the Republican nominee for Senate in Virginia?](https://polymarket.com/event/virginia-republican-senate-primary-winner) |
| 92926 | 741787 | 53988879223677816604284371878102390844624880537830418365116670073543397253455 | 2025-12-15T17:30:00Z | 2025-12-15T20:06:47Z | 目标时间 2025-12-08T17:30:00Z，实际报价时间 2025-12-08T12:00:00Z，价格0.86 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Scottie Scheffler win the 2025 PGA Tour Player of the Year award?](https://polymarket.com/event/2025-pga-tour-player-of-the-year) |
| 95006 | 787524 | 31903753668568580194519745519436307034343004688882823786562874898525719905121 | 2026-06-24T03:54:38Z | 2026-06-24T03:54:38Z | 目标时间 2026-06-17T03:54:38Z，实际报价时间 2026-06-17T00:00:00Z，价格0.968 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Laura Gillen be the Democratic nominee for NY-04?](https://polymarket.com/event/who-will-be-the-democratic-nominee-for-ny-04) |
| 95933 | 799982 | 61906352009926629820763078760693672609767768850922235085226284537681392736815 | 2026-09-17T16:01:51Z | 2026-09-17T16:01:51Z | 目标时间 2026-09-10T16:01:51Z，实际报价时间 2026-09-10T12:00:00Z，价格0.9245 | 隔离：跨年选举，公开时间不明，无重复时间戳，暂不纳入 | [Will the United Hearts Movement win the most seats in the 2025 Central African Republic National Assembly election?](https://polymarket.com/event/central-african-republic-national-assembly-election-winner) |
| 95983 | 800771 | 81174786818713261193560505453499396552702726344851023968604467996639370216099 | 2026-06-10T18:28:27Z | 2026-06-10T18:28:27Z | 目标时间 2026-06-03T18:28:27Z，实际报价时间 2026-06-03T12:00:00Z，价格0.943 | 成功 · 报价覆盖符合要求，无重复时间戳，暂保留 | [Will Mark Warner be the Democratic nominee for Senate in Virginia?](https://polymarket.com/event/virginia-democratic-senate-primary-winner) |
| 96042 | 801860 | 5113976166018537921918046981913565643538251172133329816827357899630689141451 | 2026-06-10T02:40:01Z | 2026-06-10T02:40:01Z | 目标时间 2026-06-03T02:40:01Z，实际报价时间 2026-06-03T00:00:00Z，价格0.991 | 隔离：题目北卡与条款南卡冲突，无重复时间戳，暂不纳入 | [Will Annie Andrews be the Democratic nominee for Senate in North Carolina?](https://polymarket.com/event/south-carolina-democratic-senate-primary-winner) |

## 按类别剔除的父事件

| event_id | 事件 | 原因 |
|---|---|---|
| 16390 | [Will Israel annex Lebanese territory before July?](https://polymarket.com/event/will-israel-annex-lebanese-territory-before-july) | 题目不属于体育结果、选举结果或经济统计发布 |
| 16391 | [Will Israel annex Syrian territory before July?](https://polymarket.com/event/will-israel-annex-syrian-territory-before-july) | 题目不属于体育结果、选举结果或经济统计发布 |
| 28249 | [OpenAI $1T+ valuation in 2025?](https://polymarket.com/event/openai-1t-valuation-in-2025) | 题目不属于体育结果、选举结果或经济统计发布 |
| 29001 | [Monad FDV one day after launch?](https://polymarket.com/event/monad-market-cap-fdv-one-day-after-launch) | 题目不属于体育结果、选举结果或经济统计发布 |
| 29007 | [Monad airdrop by...?](https://polymarket.com/event/monad-airdrop-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 30656 | [US recognize Somaliland by...?](https://polymarket.com/event/us-recognize-somaliland-in-2025-737) | 题目不属于体育结果、选举结果或经济统计发布 |
| 33441 | [Will Tesla launch a driverless Robotaxi service by June 30, 2026?](https://polymarket.com/event/will-tesla-launch-a-driverless-robotaxi-service-by-june-30-2026) | 题目不属于体育结果、选举结果或经济统计发布 |
| 35747 | [Next James Bond actor?](https://polymarket.com/event/next-james-bond-actor-635) | 题目不属于体育结果、选举结果或经济统计发布 |
| 36309 | [Grok 5 released by...?](https://polymarket.com/event/grok-5-released-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 38368 | [Will any World Cup game scheduled in the U.S. be relocated abroad?](https://polymarket.com/event/will-any-2026-fifa-world-cup-game-scheduled-in-the-us-be-relocated-abroad) | 赛事安排、场馆或人员动态，按体育结果口径排除 |
| 38555 | [Apple AirTags 2 priced below $30 USD at release?](https://polymarket.com/event/apple-airtags-2-priced-below-30-usd-at-release) | 题目不属于体育结果、选举结果或经济统计发布 |
| 41134 | [Israel military action against Damascus by...?](https://polymarket.com/event/israel-strike-on-damascus-by-september-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 41359 | [Israeli parliament dissolved by...?](https://polymarket.com/event/israeli-parliament-dissolved-by-october-31) | 议程、投票资格或政治程序，按选举结果口径排除 |
| 46844 | [Will China blockade Taiwan by June 30?](https://polymarket.com/event/will-china-blockade-taiwan-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 48295 | [Fannie Mae IPO Closing Market Cap](https://polymarket.com/event/fannie-mae-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48296 | [Freddie Mac IPO Closing Market Cap](https://polymarket.com/event/freddie-mac-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48297 | [Databricks IPO Closing Market Cap](https://polymarket.com/event/databricks-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48298 | [Stripe IPO Closing Market Cap](https://polymarket.com/event/stripe-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48299 | [Discord IPO Closing Market Cap](https://polymarket.com/event/discord-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48300 | [Anthropic IPO Closing Market Cap](https://polymarket.com/event/anthropic-ipo-closing-market-cap) | 资产价格或企业市值，按经济统计发布口径排除 |
| 48948 | [Will Putin meet with Zelenskyy by June 30, 2026?](https://polymarket.com/event/will-putin-meet-with-zelenskyy-by-june-30-2026) | 题目不属于体育结果、选举结果或经济统计发布 |
| 49889 | [Will Apple release a MacBook with cellular connectivity by June 30?](https://polymarket.com/event/will-apple-release-a-macbook-with-cellular-connectivity-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 52166 | [Where will Trump and Putin meet next?](https://polymarket.com/event/where-will-trump-and-putin-meet-next-584) | 题目不属于体育结果、选举结果或经济统计发布 |
| 53746 | [Which company's AI will first hit 1500 on Chatbot Arena by June 30?](https://polymarket.com/event/which-companys-ai-will-first-hit-1500-on-chatbot-arena-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 55976 | [Any US state legislature votes on secession by June 30, 2026?](https://polymarket.com/event/any-us-state-legislature-votes-on-secession-by-june-30-2026) | 议程、投票资格或政治程序，按选举结果口径排除 |
| 56504 | [First to 5k: Gold or ETH?](https://polymarket.com/event/first-to-5k-gold-or-eth) | 资产价格或企业市值，按经济统计发布口径排除 |
| 57704 | [Which company has top AI model end of June? (Style Control On)](https://polymarket.com/event/which-company-has-top-ai-model-end-of-june-style-control-on) | 题目不属于体育结果、选举结果或经济统计发布 |
| 57705 | [Which company has best AI model end of June?](https://polymarket.com/event/which-company-has-best-ai-model-end-of-june) | 题目不属于体育结果、选举结果或经济统计发布 |
| 57708 | [Which company has second best AI model end of June?](https://polymarket.com/event/which-company-has-second-best-ai-model-end-of-june) | 题目不属于体育结果、选举结果或经济统计发布 |
| 57711 | [Largest Company end of June?](https://polymarket.com/event/largest-company-end-of-june-712) | 资产价格或企业市值，按经济统计发布口径排除 |
| 60171 | [Will Israel annex Gaza territory by June 30 2026?](https://polymarket.com/event/will-israel-annex-gaza-territory-by-2026) | 题目不属于体育结果、选举结果或经济统计发布 |
| 62656 | [Next Vice Chair of China’s Central Military Commission (CMC)?](https://polymarket.com/event/next-vice-chair-of-chinas-central-military-commission-cmc) | 题目不属于体育结果、选举结果或经济统计发布 |
| 64726 | [Billionaire one-time wealth tax on California ballot?](https://polymarket.com/event/billionaire-one-time-wealth-tax-on-california-ballot) | 议程、投票资格或政治程序，按选举结果口径排除 |
| 67201 | [Will Jia Yueting enter mainland China by...?](https://polymarket.com/event/will-jia-yueting-enter-mainland-china-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 71692 | [Khamenei out as Supreme Leader of Iran by June 30?](https://polymarket.com/event/khamenei-out-as-supreme-leader-of-iran-by-june-30-747) | 题目不属于体育结果、选举结果或经济统计发布 |
| 72437 | [Mamdani opens city-owned grocery store  by June 30?](https://polymarket.com/event/mamdani-opens-city-owned-grocery-store-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 72458 | [Will Nancy Pelosi announce her retirement by...?](https://polymarket.com/event/will-nancy-pelosi-announce-her-retirement-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 73042 | [Will Trump be impeached by June 30?](https://polymarket.com/event/will-trump-be-impeached-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 73197 | [US Treasury transactions on blockchain by June 30?](https://polymarket.com/event/us-treasury-transactions-on-blockchain-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 75567 | [Will an FBI top ten most wanted fugitive be captured by June 2026?](https://polymarket.com/event/will-an-fbi-top-ten-most-wanted-fugitive-be-captured-by-june-2026) | 题目不属于体育结果、选举结果或经济统计发布 |
| 75684 | [OpenAI receives federal backstop for infrastructure before July?](https://polymarket.com/event/openai-receives-federal-backstop-for-infrastructure-before-july) | 题目不属于体育结果、选举结果或经济统计发布 |
| 78468 | [Which cities will Waymo launch in by June 30?](https://polymarket.com/event/which-cities-will-waymo-launch-in-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 78470 | [How many cities will Waymo operate in by June 30?](https://polymarket.com/event/how-many-cities-will-waymo-operate-in-by-june-30-2026) | 题目不属于体育结果、选举结果或经济统计发布 |
| 78498 | [Washington Commanders agree to name stadium after Trump?](https://polymarket.com/event/washington-commanders-agree-to-name-stadium-after-trump) | 赛事安排、场馆或人员动态，按体育结果口径排除 |
| 79050 | [Will a Chinese AI model become #1 by June 30?](https://polymarket.com/event/will-a-chinese-ai-model-become-1-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 79061 | [Will Tesla launch robotaxis in California by June 30?](https://polymarket.com/event/will-tesla-launch-robotaxis-in-california-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 79078 | [Will Sam Altman get OpenAI equity by June 30?](https://polymarket.com/event/will-sam-altman-get-openai-equity-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 79906 | [Will another AI-generated song reach number 1 on any Billboard chart by June 30?](https://polymarket.com/event/will-another-ai-generated-song-reach-number-1-on-any-billboard-chart-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 80149 | [Will xAI release a dLLM by June 30?](https://polymarket.com/event/will-xai-release-a-dllm-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 80763 | [Aleksandar Vučić out as Serbian President by...?](https://polymarket.com/event/aleksandar-vui-out-as-serbian-president-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 83930 | [Will the UK designate the IRGC a terrorist organization by June 30?](https://polymarket.com/event/will-the-uk-designate-the-irgc-a-terrorist-organization-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 85784 | [Will Ubisoft announce bankruptcy by June 30?](https://polymarket.com/event/will-ubisoft-announce-bankruptcy-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 86306 | [New Half-Life game by...?](https://polymarket.com/event/new-half-life-game-by) | 题目不属于体育结果、选举结果或经济统计发布 |
| 86318 | [Which countries will recognize Israel by June 30?](https://polymarket.com/event/which-countries-will-recognize-israel-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 89548 | [Labour leadership election scheduled by ...?](https://polymarket.com/event/labour-leadership-election-scheduled-by) | 议程、投票资格或政治程序，按选举结果口径排除 |
| 91444 | [Ukraine officially agrees to a US backed ceasefire framework by...?](https://polymarket.com/event/ukraine-officially-agrees-to-a-us-backed-ceasefire-framework-in-2025) | 题目不属于体育结果、选举结果或经济统计发布 |
| 94347 | [Timothy Chalamet confirmed to be EsDeeKid by June 30?](https://polymarket.com/event/timothy-chalamet-confirmed-to-be-esdeekid-by-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 95130 | [Will Elon Musk go on Joe Rogan before June 30?](https://polymarket.com/event/will-elon-musk-go-on-joe-rogan-before-june-30) | 题目不属于体育结果、选举结果或经济统计发布 |
| 95247 | [Will s1mple retire by June 30?](https://polymarket.com/event/will-s1mple-retire-before-2027) | 赛事安排、场馆或人员动态，按体育结果口径排除 |
| 95285 | [Nocries signs for a pro CS2 organization by June 30?](https://polymarket.com/event/nocries-signs-for-a-pro-cs2-organization-by-june-30) | 赛事安排、场馆或人员动态，按体育结果口径排除 |
| 95353 | [Israel strikes Iran by June 30, 2026?](https://polymarket.com/event/israel-strikes-iran-by-june-30-2026) | 题目不属于体育结果、选举结果或经济统计发布 |


## Step 7.1 抽查记录

抽查 3 条入选、2 条剔除。时间均为 UTC，行号从 1 开始，CSV 表头计入行号。按原表揭晓时间减 7 天，在目标时刻前 48 小时至目标时刻（含两端）取最后一条 Yes 报价。5 条合约的时间戳均无重复，事件文件均显示 closed=true、umaResolutionStatus=resolved。

| 审计表行 / 快照行 | market_id | 目标时间 | 实际报价或缺失原因 | 结算结果 | 问题与处理 |
|---|---|---|---|---|---|
| 39 / 2 | 564161 | 2026-05-10T23:43:28Z | 2026-05-10T12:00:00Z，价格 0.008 | No（y=0） | 报价和标签与快照一致，保留 |
| 44 / 8 | 599323 | 2026-06-03T01:23:00Z | 2026-06-03T00:00:00Z，价格 0.961 | Yes（y=1） | 报价和标签与快照一致，保留 |
| 68 / 28 | 679583 | 2026-06-24T01:36:00Z | 2026-06-24T00:00:00Z，价格 0.8385 | Yes（y=1） | 报价和标签与快照一致，保留 |
| 50 / — | 643606 | 2026-04-12T22:32:00Z | 窗口内 0 条，目标前最后报价为 2026-04-09T00:00:00Z，价格 0.013 | No（y=0） | 报价超过 48 小时，维持剔除，不补值 |
| 51 / — | 643662 | 2026-04-12T22:34:00Z | 窗口内 0 条，目标前最后报价为 2026-04-09T00:00:00Z，价格 0.0005 | No（y=0） | 报价超过 48 小时，维持剔除，不补值 |

### 原始证据

事件文件按 event_id 和 market_id 定位，核对 outcomes、clobTokenIds 和 outcomePrices。历史文件按时间戳 t 定位价格 p。

- **564161** 的结算证据见 `page_0.json`（event_id=32754），报价证据见 `data/raw/history_73768610008619570600930429495180540710817177537162503586781057110775077618432.json`（t=1778414400）。
- **599323** 的结算证据见 `page_20.json`（event_id=45018），报价证据见 `data/raw/history_51273396751548994017117054764897754414228591289652072971120018616721173971444.json`（t=1780444800）。
- **679583** 的结算证据见 `page_60.json`（event_id=80037），报价证据见 `data/raw/history_48714878742478150158250551677796960499441604349676131777687291362760275604844.json`（t=1782259200）。
- **643606** 的结算证据见 `page_40.json`（event_id=63293），报价证据见 `data/raw/history_84009394111314874316140152291323207692053726947707793012553568605128422549602.json`（窗口起点 2026-04-10T22:32:00Z，末次可查报价 t=1775692800）。
- **643662** 的结算证据见 `page_40.json`（event_id=63294），报价证据见 `data/raw/history_105177388789502602197872698612605724938855302986974465692626447592127707757180.json`（窗口起点 2026-04-10T22:34:00Z，末次可查报价 t=1775692800）。
