# 分布式估计术语库 v3

## 使用说明

|项目|说明|
|---|---|
|分布式估计术语库 v3|按编号查阅。candidate 表示待审，使用时须核对定义和成立条件。|
|写后检查|规则命中供人工复核。缩写首次出现时宜给出全称。|

## 中英术语库

|编号|中文首选|英文首选|缩写|中文可选|英文可选|适用范围|领域|语步|定义与边界|状态|evidence_tier|
|---|---|---|---|---|---|---|---|---|---|---|---|
|TERM-0001|无线传感器网络|wireless sensor network(s)|WSN(s)|[]|[]|global|系统场景|general|由大量传感节点通过无线链路协作完成感知、通信与估计的网络。|approved|T1_TopJournal|
|TERM-0002|信息物理系统|cyber-physical system(s)|CPS|[]|[]|global|系统场景|general|计算、通信与物理过程深度耦合的控制系统；安全估计文献常用。|approved|T1_TopJournal|
|TERM-0003|网络化系统|networked system(s)||[]|[]|global|系统场景|general|经通信网络连接传感器、控制器和估计器的系统，强调时延、丢包和调度约束。|approved|T1_TopJournal|
|TERM-0004|多智能体系统|multi-agent system(s)|MAS|[]|[]|global|系统场景|general|多个具有通信、协同或一致性目标的智能体组成的系统。|approved|T1_TopJournal|
|TERM-0005|智能电网|smart grid||[]|[]|global|系统场景|general|电力系统状态估计、虚假数据注入和 DoS 安全估计的典型应用场景。|approved|T1_TopJournal|
|TERM-0006|微电网|microgrid(s)||[]|[]|global|系统场景|general|可并网或孤岛运行的小型电力系统；直流微电网状态估计常用。|approved|T1_TopJournal|
|TERM-0007|直流微电网|DC microgrid(s)||[]|[]|global|系统场景|general|以直流母线和电力电子变换器为主的微电网，适合即插即用设备接入。|reviewed|T4_Candidate|
|TERM-0008|邻居节点|neighboring node(s)||[]|[]|global|系统场景|general|通信拓扑中与当前节点直接相连并可交换信息的节点。|approved|T1_TopJournal|
|TERM-0009|通信拓扑|communication topology||[]|[]|global|系统场景|general|节点间通信连接关系，通常用图、邻接矩阵或拉普拉斯矩阵描述。|approved|T1_TopJournal|
|TERM-0010|切换拓扑|switching topology||[]|[]|global|系统场景|general|通信图随时间在多个拓扑间切换，常用马尔可夫链或切换信号建模。|approved|T1_TopJournal|
|TERM-0011|状态估计|state estimation||[]|[]|global|估计融合|general|利用含噪量测和系统模型估计内部状态的过程。|approved|T1_TopJournal|
|TERM-0012|分布式状态估计|distributed state estimation|DSE|[]|[]|global|估计融合|general|各节点利用本地量测和邻居信息协同获得状态估计，无中心融合节点或中心节点作用较弱。|approved|T1_TopJournal|
|TERM-0013|分布式滤波|distributed filtering||[]|[]|global|估计融合|general|以滤波递推形式实现的分布式状态估计，强调预测—更新和误差协方差。|approved|T1_TopJournal|
|TERM-0014|分布式融合估计|distributed fusion estimation||[]|[]|global|估计融合|general|先形成局部估计，再通过融合准则综合多节点/多传感器信息。|approved|T1_TopJournal|
|TERM-0015|集中式融合|centralized fusion||[]|[]|global|估计融合|general|所有原始量测送至融合中心统一处理，通常全局最优但通信和计算负担高。|approved|T1_TopJournal|
|TERM-0016|融合中心|fusion center|FC|[]|[]|global|估计融合|general|集中式或分层融合结构中负责汇总信息的节点/计算单元。|approved|T1_TopJournal|
|TERM-0017|局部估计|local estimate(s)||[]|[]|global|估计融合|general|单个传感器或节点基于自身信息得到的状态估计。|approved|T1_TopJournal|
|TERM-0018|融合估计值|fused estimate(s)||[]|[]|global|估计融合|general|融合局部估计或量测后得到的最终状态估计。|approved|T1_TopJournal|
|TERM-0019|序贯融合|sequential fusion||[]|[]|global|估计融合|general|按传感器到达顺序逐步融合，避免一次性处理高维量测或高维协方差。|approved|T1_TopJournal|
|TERM-0020|分层序贯融合|hierarchical sequential fusion||[]|[]|global|估计融合|general|先在簇内/低层序贯融合，再向上层融合中心汇总的结构。|reviewed|T4_Candidate|
|TERM-0021|协方差交叉融合|covariance intersection fusion|CI|[]|[]|global|估计融合|general|标准 CI 在未知互相关时对各估计的信息矩阵作凸组合，再求逆得到融合矩阵。覆盖结论须满足输入一致性等条件。|approved|T1_TopJournal|
|TERM-0022|序贯协方差交叉|sequential covariance intersection|SCI|[]|[]|global|估计融合|general|将多个局部估计按顺序进行 CI 融合，以降低批量优化权重的计算量。|approved|T1_TopJournal|
|TERM-0023|快速协方差交叉|fast covariance intersection|FCI|[]|[]|global|估计融合|general|通过解析或近似权重快速确定 CI 融合系数，减少优化计算时间。|approved|T1_TopJournal|
|TERM-0024|矩阵加权融合|matrix-weighted fusion||[]|[]|global|估计融合|general|以矩阵权重对局部估计加权，通常在线性最小方差准则下利用互协方差计算权重。|approved|T1_TopJournal|
|TERM-0025|对角矩阵加权|diagonal matrix weighting||[]|[]|global|估计融合|general|将权重矩阵限制为对角阵，以减少互协方差建模和计算复杂度。|approved|T1_TopJournal|
|TERM-0026|标量加权|scalar weighting||[]|[]|global|估计融合|general|各局部估计采用标量权重融合，结构最简单但精度通常低于矩阵加权。|approved|T1_TopJournal|
|TERM-0027|加权状态融合滤波器|weighted state fusion filter||[]|[]|global|估计融合|general|对状态估计（而非量测）按矩阵、对角阵或标量权重进行融合的滤波器。|approved|T1_TopJournal|
|TERM-0028|最优线性递推融合估计|optimal linear recursive fusion estimation||[]|[]|global|估计融合|general|在给定噪声和时延/丢包模型下，以递推形式计算线性最小方差融合估计。|approved|T1_TopJournal|
|TERM-0029|一致性滤波|consensus filter(ing)||[]|[]|global|估计融合|general|通过邻居间一致性迭代使各节点估计或信息矩阵趋同的分布式滤波方法。|approved|T1_TopJournal|
|TERM-0030|信息矩阵一致性|information matrix consensus||[]|[]|global|估计融合|general|对信息矩阵及其信息向量进行一致性迭代的分布式信息滤波形式。|approved|T1_TopJournal|
|TERM-0031|卡尔曼滤波|Kalman filtering|KF|[]|[]|global|估计融合|general|线性高斯系统中按预测—更新递推最小方差状态估计的经典方法。|approved|T1_TopJournal|
|TERM-0032|扩展卡尔曼滤波|extended Kalman filtering|EKF|[]|[]|global|估计融合|general|通过一阶 Taylor 线性化处理非线性状态和量测方程的卡尔曼滤波变体。|approved|T1_TopJournal|
|TERM-0033|无迹卡尔曼滤波|unscented Kalman filtering|UKF|[]|[]|global|估计融合|general|利用 Sigma 点和无迹变换传播非线性均值、协方差的滤波方法。|approved|T1_TopJournal|
|TERM-0034|容积卡尔曼滤波|cubature Kalman filtering|CKF|[]|[]|global|估计融合|general|基于球面—径向容积准则进行数值积分的非线性高斯滤波方法。|approved|T1_TopJournal|
|TERM-0035|无迹信息滤波|unscented information filter|UIF|[]|[]|global|估计融合|general|UKF 的信息形式，适合分布式信息矩阵累加与一致性融合。|approved|T1_TopJournal|
|TERM-0036|交互式多模型|interacting multiple model|IMM|[]|[]|global|估计融合|general|用多个模型匹配不同运动/攻击模式，并通过模型概率交互混合的估计框架。|approved|T1_TopJournal|
|TERM-0037|变分贝叶斯|variational Bayesian|VB|[]|[]|global|估计融合|general|用变分推断近似未知噪声方差、模型参数或后验分布的方法。|approved|T1_TopJournal|
|TERM-0038|新息|innovation||[]|[]|global|估计融合|general|实际量测与预测量测之差，是卡尔曼更新和新息型攻击检测的核心信号。|approved|T1_TopJournal|
|TERM-0039|卡尔曼增益|Kalman gain||[]|[]|global|估计融合|general|根据预测协方差和量测噪声确定量测更新权重的增益矩阵。|approved|T1_TopJournal|
|TERM-0040|估计误差协方差|estimation error covariance||[]|[]|global|估计融合|general|刻画状态估计误差二阶矩/不确定度的核心矩阵。|approved|T1_TopJournal|
|TERM-0041|事件触发通信|event-triggered communication||[]|[]|global|通信机制|general|仅当触发条件满足时传输数据，以降低通信率和网络负载。|approved|T1_TopJournal|
|TERM-0042|事件触发机制|event-triggering mechanism|ETM|[]|[]|global|通信机制|general|由触发误差、阈值和动态变量等构成的是否发送数据的规则。|approved|T1_TopJournal|
|TERM-0043|随机事件触发机制|stochastic event-triggering mechanism||[]|[]|global|通信机制|general|触发时刻或触发判决含随机变量/概率规则的事件触发机制。|approved|T1_TopJournal|
|TERM-0044|动态事件触发机制|dynamic event-triggering mechanism||[]|[]|global|通信机制|general|在静态阈值中引入内部动态变量，以进一步调节触发频率。|approved|T1_TopJournal|
|TERM-0045|记忆型事件触发机制|memory-based event-triggering mechanism||[]|[]|global|通信机制|general|利用历史误差或历史触发数据构造触发条件的机制。|reviewed|T4_Candidate|
|TERM-0046|异步触发|asynchronous triggering||[]|[]|global|通信机制|general|不同节点/传感器按各自触发时刻或采样周期传输，不要求全局同步。|approved|T1_TopJournal|
|TERM-0047|触发条件|triggering condition||[]|[]|global|通信机制|general|判断是否释放数据的不等式或概率规则。|approved|T1_TopJournal|
|TERM-0048|触发阈值|triggering threshold||[]|[]|global|通信机制|general|触发条件中的阈值参数，可分为固定、相对、自适应或动态阈值。|approved|T1_TopJournal|
|TERM-0049|触发时刻|triggering instant(s)||[]|[]|global|通信机制|general|触发条件满足并产生一次传输的离散时刻。|approved|T1_TopJournal|
|TERM-0050|释放时刻|release instant(s)||[]|[]|global|通信机制|general|触发后数据包被释放/发送的时刻；网络有时延时常与采样时刻区分。|approved|T1_TopJournal|
|TERM-0051|触发间隔|inter-event time||[]|[]|global|通信机制|general|相邻两次触发之间的时间长度；连续时间系统需排除无限密集触发。|approved|T1_TopJournal|
|TERM-0052|芝诺行为|Zeno behavior||[]|[]|global|通信机制|general|有限时间内发生无限次触发/更新的现象，事件触发设计需证明其不存在。|approved|T1_TopJournal|
|TERM-0053|通信率|communication rate||[]|[]|global|通信机制|general|实际通信/触发次数占采样或总通信机会的比例，用于衡量通信资源节省。|approved|T1_TopJournal|
|TERM-0054|平均通信率|average communication rate||[]|[]|global|通信机制|general|一段时间或多个节点上通信率的平均值。|approved|T1_TopJournal|
|TERM-0055|触发次数|number of triggering events||[]|[]|global|通信机制|general|仿真中事件被触发的总次数，常用于比较通信负担。|approved|T1_TopJournal|
|TERM-0056|通信负担|communication burden||[]|[]|global|通信机制|general|网络传输数据量、频率和带宽占用等资源压力。|approved|T1_TopJournal|
|TERM-0057|带宽受限|bandwidth-limited||[]|[]|global|通信机制|general|通信信道容量或允许传输的节点数/包数受限。|approved|T1_TopJournal|
|TERM-0058|轮询通信协议|Round-Robin protocol|RR|[]|[]|global|通信机制|general|按固定周期顺序授予各节点信道访问权的调度协议。|approved|T1_TopJournal|
|TERM-0059|数据驱动传输策略|data-driven transmission strategy||[]|[]|global|通信机制|general|依据量测、估计误差或数据重要性决定是否/如何传输的策略。|approved|T1_TopJournal|
|TERM-0060|网络诱导时延|network-induced delay||["网络诱导延迟"]|[]|global|非理想条件|general|数据经网络传输产生的时延，可能随机、时变或受协议调度影响。|approved|T1_TopJournal|
|TERM-0061|随机时延|random delay(s)||[]|[]|global|非理想条件|general|时延大小或是否发生由随机过程描述。|approved|T1_TopJournal|
|TERM-0062|一步随机时延|one-step random delay||[]|[]|global|非理想条件|general|量测只可能延迟一个采样周期，常用伯努利变量建模。|reviewed|T4_Candidate|
|TERM-0063|量测时延|measurement delay(s)||[]|[]|global|非理想条件|general|传感器量测到达估计器时晚于采样时刻；中文标题常写“观测滞后”。|approved|T1_TopJournal|
|TERM-0064|随机量测时滞和随机丢包|random measurement delays and packet dropouts||[]|[]|global|非理想条件|general|同一量测链路同时存在延迟和丢失，需统一建模并补偿。|approved|T1_TopJournal|
|TERM-0065|数据丢包|packet dropout(s)||[]|[]|global|非理想条件|general|传输的数据包未成功到达接收端；估计文献常用伯努利序列描述。|approved|T1_TopJournal|
|TERM-0066|丢包补偿|packet dropout compensation||[]|[]|global|非理想条件|general|用保持输入、预测值或补偿器填补丢失时刻的数据。|approved|T1_TopJournal|
|TERM-0067|量测缺失|missing measurements||[]|[]|global|非理想条件|general|某时刻没有可用量测，可能源于丢包、传感器失效或调度未接通。|approved|T1_TopJournal|
|TERM-0068|随机观测滞后和丢失|random observation delays and missing measurements||[]|[]|global|非理想条件|general|观测包随机延迟、重复或丢失的复合非理想量测模型。|approved|T1_TopJournal|
|TERM-0069|衰减量测|fading measurements||[]|[]|global|非理想条件|general|接收量测幅值或可用性随随机系数衰减，常用于信道/传感器增益退化模型。|approved|T1_TopJournal|
|TERM-0070|衰减观测率|fading measurement rate(s)||[]|[]|global|非理想条件|general|描述衰减量测随机变量的均值、方差或衰减程度参数；中文论文题名中的“衰减观测率”对应此表达。|approved|T1_TopJournal|
|TERM-0071|传感器增益退化|sensor gain degradation||[]|[]|global|非理想条件|general|传感器增益随时间或随机因素下降，导致量测幅值失真。|approved|T1_TopJournal|
|TERM-0072|伯努利随机变量|Bernoulli random variable||[]|[]|global|非理想条件|general|取 0/1 的随机变量，用于建模丢包、时延、攻击发生或传输成功。|approved|T1_TopJournal|
|TERM-0073|马尔可夫链|Markov chain||[]|[]|global|非理想条件|general|状态按马尔可夫转移概率切换的随机过程，用于拓扑、时延或攻击模式。|approved|T1_TopJournal|
|TERM-0074|过程噪声|process noise||[]|[]|global|噪声建模|general|系统状态演化方程中的随机扰动。|approved|T1_TopJournal|
|TERM-0075|量测噪声|measurement noise||[]|[]|global|噪声建模|general|传感器量测方程中的随机误差。|approved|T1_TopJournal|
|TERM-0076|零均值白噪声|zero-mean white noise||[]|[]|global|噪声建模|general|均值为零且不同时刻不相关的噪声序列。|approved|T1_TopJournal|
|TERM-0077|相关噪声|correlated noises||[]|[]|global|噪声建模|general|过程噪声与量测噪声、不同传感器噪声或不同时刻噪声之间存在相关性。|approved|T1_TopJournal|
|TERM-0078|互相关噪声|cross-correlated noises||[]|[]|global|噪声建模|general|同一时刻不同噪声源（如过程噪声与量测噪声、传感器间噪声）相关。|approved|T1_TopJournal|
|TERM-0079|自相关噪声|autocorrelated noises||[]|[]|global|噪声建模|general|同一噪声序列在不同时刻相关，也称时间相关噪声。|approved|T1_TopJournal|
|TERM-0080|同步相关噪声|synchronously correlated noises||[]|[]|global|噪声建模|general|同一采样时刻相关的过程与量测噪声；中文“同步相关”指同期相关。|approved|T1_TopJournal|
|TERM-0081|乘性噪声|multiplicative noise||[]|[]|global|噪声建模|general|噪声以系数乘以状态/量测的方式进入方程，区别于直接相加的加性噪声。|approved|T1_TopJournal|
|TERM-0082|加性噪声|additive noise||[]|[]|global|噪声建模|general|以相加方式进入状态或量测方程的噪声。|approved|T1_TopJournal|
|TERM-0083|有色噪声|colored noise||[]|[]|global|噪声建模|general|时间相关、功率谱非平坦的噪声，常需增广状态或成形滤波器处理。|approved|T1_TopJournal|
|TERM-0084|不确定噪声方差|uncertain noise variances||[]|[]|global|噪声建模|general|噪声协方差/方差未知、时变或仅知上下界，需鲁棒或自适应估计。|approved|T1_TopJournal|
|TERM-0085|模型不确定性|model uncertainty||[]|[]|global|噪声建模|general|系统参数、矩阵或结构存在未知偏差。|approved|T1_TopJournal|
|TERM-0086|网络攻击|cyber attack(s)||[]|[]|global|安全估计|general|作用于通信、计算或控制链路的恶意行为总称。|approved|T1_TopJournal|
|TERM-0087|拒绝服务攻击|denial-of-service attack||[]|[]|global|安全估计|general|通过占用信道、阻断通信或耗尽资源使数据不可用的攻击。|approved|T1_TopJournal|
|TERM-0088|干扰攻击|jamming attack(s)||[]|[]|global|安全估计|general|攻击者发射干扰信号降低信噪比或阻断无线接收。|approved|T1_TopJournal|
|TERM-0089|欺骗攻击|deception attack(s)||[]|[]|global|安全估计|general|通过篡改数据、注入虚假信息或冒充身份破坏数据真实性的攻击类别。|approved|T1_TopJournal|
|TERM-0090|虚假数据注入攻击|false data injection attack|FDI attack|[]|[]|global|安全估计|general|向量测、控制或通信数据中注入精心构造的虚假向量以误导估计。|approved|T1_TopJournal|
|TERM-0091|重放攻击|replay attack(s)||[]|[]|global|安全估计|general|录制并延迟/重复发送合法数据以绕过检测或破坏系统状态。|approved|T1_TopJournal|
|TERM-0092|隐蔽攻击|stealthy attack(s)||[]|[]|global|安全估计|general|强调攻击信号经过设计以躲避残差检测或降低被发现概率。|approved|T1_TopJournal|
|TERM-0093|隐蔽攻击（零动态/隐蔽通道类）|covert attack(s)||[]|[]|global|安全估计|general|在 CPS 控制理论中常指利用系统模型构造、对检测器近乎不可见的攻击。|approved|T1_TopJournal|
|TERM-0094|窃听攻击|eavesdropping attack(s)||[]|[]|global|安全估计|general|被动截获通信数据并推断系统状态或隐私信息的攻击。|approved|T1_TopJournal|
|TERM-0095|合谋攻击|collusion attack(s)||[]|[]|global|安全估计|general|多个恶意节点或窃听者共享信息、联合推断合法节点私有状态。|reviewed|T4_Candidate|
|TERM-0096|安全状态估计|secure state estimation||[]|[]|global|安全估计|general|在攻击、故障或恶意数据存在时仍获得可信状态估计。|approved|T1_TopJournal|
|TERM-0097|弹性估计|resilient estimation||["韧性估计"]|[]|global|安全估计|general|在攻击、丢包或故障下保持性能并快速恢复的估计方法。|approved|T1_TopJournal|
|TERM-0098|攻击检测|attack detection||[]|[]|global|安全估计|general|利用残差、检测器、机器学习或阈值判断攻击是否发生。|approved|T1_TopJournal|
|TERM-0099|攻击估计|attack estimation||[]|[]|global|安全估计|general|估计或重建注入攻击信号的大小、位置或波形。|approved|T1_TopJournal|
|TERM-0100|区间观测器|interval observer||[]|[]|global|安全估计|general|构造状态上下界区间的观测器，用于攻击检测、故障估计或鲁棒状态估计。|approved|T1_TopJournal|
|TERM-0101|残差|residual(s)||[]|[]|global|安全估计|general|量测与模型预测之间用于故障/攻击检测的信号。|approved|T1_TopJournal|
|TERM-0102|误报率|false alarm rate||[]|[]|global|安全估计|general|无攻击/故障时检测器错误报警的概率。|approved|T1_TopJournal|
|TERM-0103|漏检率|missed detection rate||[]|[]|global|安全估计|general|攻击已发生但检测器未报警的概率。|approved|T1_TopJournal|
|TERM-0104|隐私保护（形容词性）|privacy-preserving||[]|[]|global|隐私安全|general|方法、算法或协议在数据交互中防止私有信息泄露时的标准定语。|approved|T1_TopJournal|
|TERM-0105|隐私保护（名词性）|privacy preservation||[]|[]|global|隐私安全|general|隐私不被未授权推断或获取这一目标/过程。|approved|T1_TopJournal|
|TERM-0106|隐私泄露|privacy leakage||[]|[]|global|隐私安全|general|私有状态、梯度、量测或用户习惯被未授权推断。|approved|T1_TopJournal|
|TERM-0107|隐私—效用权衡|privacy-utility trade-off||[]|["privacy-utility tradeoff"]|global|隐私安全|general|隐私增强通常以估计精度、优化收敛性或数据可用性下降为代价。|reviewed|T4_Candidate|
|TERM-0108|同态加密|homomorphic encryption|HE|[]|[]|global|密码学|general|允许在密文上执行特定代数运算、解密后得到对应明文运算结果的加密体制。|approved|T1_TopJournal|
|TERM-0109|部分同态加密|partially homomorphic encryption|PHE|[]|[]|global|密码学|general|密码学严格分类中指仅支持加法或乘法一种同态运算且运算次数不受限的体制；中文控制论文常称“半同态加密”，英文原文可能写作 semi-homomorphic encryption。|reviewed|T4_Candidate|
|TERM-0110|全同态加密|fully homomorphic encryption|FHE|[]|[]|global|密码学|general|支持密文域任意加法和乘法运算的加密体制；计算能力强但开销通常显著高于 PHE。|approved|T1_TopJournal|
|TERM-0111|加法同态性|additive homomorphism||[]|[]|global|密码学|general|密文乘积/加法运算解密后对应明文加法，是安全 CI、求和与平均的关键性质。|approved|T1_TopJournal|
|TERM-0112|乘法同态|multiplicative homomorphism||[]|[]|global|密码学|general|支持密文乘法对应明文乘法的性质；ElGamal 类体制常具有乘法同态性。|approved|T1_TopJournal|
|TERM-0113|改进 Paillier 密码体制|modified Paillier cryptosystem||[]|[]|global|密码学|general|在标准 Paillier 加法同态公钥体制上改进编码、密钥或融合计算流程的方案。|approved|T1_TopJournal|
|TERM-0114|ElGamal 加密体制|ElGamal cryptosystem||[]|[]|global|密码学|general|基于离散对数困难问题的公钥加密体制，可具有乘法同态性。|approved|T1_TopJournal|
|TERM-0115|公钥|public key||["公开密钥"]|[]|global|密码学|general|可公开分发、用于加密或验签的密钥。|approved|T1_TopJournal|
|TERM-0116|私钥|private key||[]|[]|global|密码学|general|由接收方秘密保存、用于解密或签名的密钥。|approved|T1_TopJournal|
|TERM-0117|明文|plaintext||[]|[]|global|密码学|general|加密前的原始数据或编码后的数值消息。|approved|T1_TopJournal|
|TERM-0118|密文|ciphertext||[]|[]|global|密码学|general|加密后传输或参与运算的数据。|approved|T1_TopJournal|
|TERM-0119|加密—解密融合估计|encryption-decryption fusion estimation||[]|[]|global|密码学|general|发送端加密局部估计、在密文或解密后完成融合，以抵御窃听的估计框架。|reviewed|T4_Candidate|
|TERM-0120|安全聚合|secure aggregation||[]|[]|global|密码学|general|在不暴露个体数据的前提下完成求和、平均或融合权重聚合。|approved|T1_TopJournal|
|TERM-0121|端到端加密|end-to-end encryption||[]|[]|global|密码学|general|数据仅在通信两端可解密，中间节点和窃听者只能获得密文。|reviewed|T4_Candidate|
|TERM-0122|差分隐私|differential privacy|DP|[]|[]|global|隐私机制|general|通过受控随机噪声使单条数据是否参与对输出分布影响受限的隐私框架。|approved|T1_TopJournal|
|TERM-0123|隐私预算|privacy budget|ε (epsilon)|[]|[]|global|隐私机制|general|差分隐私参数，通常 ε 越小隐私保护越强而数据效用越低。|approved|T1_TopJournal|
|TERM-0124|敏感度|sensitivity||[]|[]|global|隐私机制|general|相邻数据集变化引起查询函数输出的最大变化量，决定噪声尺度。|approved|T1_TopJournal|
|TERM-0125|拉普拉斯机制|Laplace mechanism||[]|[]|global|隐私机制|general|对数值输出添加尺度与敏感度、隐私预算相关的 Laplace 噪声。|reviewed|T4_Candidate|
|TERM-0126|高斯机制|Gaussian mechanism||[]|[]|global|隐私机制|general|添加高斯噪声以满足 (ε,δ)-差分隐私的机制。|approved|T1_TopJournal|
|TERM-0127|随机偏移量|random offset||[]|[]|global|隐私机制|general|叠加在真实状态上的偏移/掩码，用于隐藏初值，并通过算法设计消除其对最终结果的影响。|approved|T1_TopJournal|
|TERM-0128|随机扰动|random perturbation||[]|[]|global|隐私机制|general|为掩盖状态、梯度或量测而加入的随机变化；在 DP 中通常有严格分布和预算。|approved|T1_TopJournal|
|TERM-0129|状态分解|state decomposition|SD|[]|[]|global|隐私机制|general|将智能体状态拆分为多个子状态或虚拟状态，使真实初值不直接暴露的隐私方法。|approved|T1_TopJournal|
|TERM-0130|人工噪声|artificial noise||[]|[]|global|隐私机制|general|主动注入传输估计或编码信号中的噪声，以降低窃听者推断质量。|approved|T1_TopJournal|
|TERM-0131|隐写术|steganography||[]|[]|global|隐私机制|general|把隐私信息或编码信息隐藏在看似正常的通信数据中的技术。|approved|T1_TopJournal|
|TERM-0132|联邦学习|federated learning|FL|[]|[]|global|隐私机制|general|节点在本地训练模型、仅交换模型参数或梯度的分布式机器学习框架。|approved|T1_TopJournal|
|TERM-0133|联邦控制|federated control||[]|[]|global|隐私机制|general|借鉴联邦学习的数据不动、参数/控制策略协同更新思想的分布式控制范式。|approved|T1_TopJournal|
|TERM-0134|平均一致性|average consensus||[]|[]|global|分布式优化|general|各智能体通过邻居迭代使状态收敛到初始值平均值的协议。|approved|T1_TopJournal|
|TERM-0135|一致性协议|consensus protocol||[]|[]|global|分布式优化|general|驱动节点状态趋同的局部交互规则。|approved|T1_TopJournal|
|TERM-0136|分布式优化|distributed optimization||[]|[]|global|分布式优化|general|多节点协同最小化全局目标函数，仅交换局部变量、梯度或对偶信息。|approved|T1_TopJournal|
|TERM-0137|经济调度|economic dispatch|ED|[]|[]|global|分布式优化|general|在供需平衡和机组约束下最小化发电成本的电力系统优化问题。|approved|T1_TopJournal|
|TERM-0138|梯度跟踪|gradient tracking||[]|[]|global|分布式优化|general|在有向/非平衡网络中跟踪全局梯度或局部梯度平均值的技术。|approved|T1_TopJournal|
|TERM-0139|拉普拉斯矩阵|Laplacian matrix||[]|[]|global|分布式优化|general|描述图节点度与邻接关系的矩阵，常用于一致性和稳定性分析。|approved|T1_TopJournal|
|TERM-0140|均方误差|mean square error|MSE|[]|["mean squared error"]|global|指标搭配|general|误差平方或向量误差平方范数的期望，仿真可用样本平方均值估计。|approved|T1_TopJournal|
|TERM-0141|均方根误差|root mean square error|RMSE|[]|[]|global|指标搭配|general|MSE 平方根，量纲与状态相同，便于解释跟踪误差。|approved|T1_TopJournal|
|TERM-0142|平均均方根误差|average root mean square error|ARMSE|[]|[]|global|指标搭配|general|对时间、蒙特卡洛次数或节点平均后的 RMSE。|approved|T1_TopJournal|
|TERM-0143|协方差矩阵的迹|trace of covariance matrix||[]|[]|global|指标搭配|general|协方差矩阵对角线元素之和，常用作总不确定度或融合权重优化目标。|approved|T1_TopJournal|
|TERM-0144|估计精度|estimation accuracy||[]|[]|global|指标搭配|general|估计值接近真实状态的程度，常用 RMSE、误差协方差或 ARMSE 衡量。|approved|T1_TopJournal|
|TERM-0145|有界性|boundedness||[]|[]|global|指标搭配|general|误差、协方差或状态在一定条件下不会发散的性质。|approved|T1_TopJournal|
|TERM-0146|均方有界|bounded in mean square||[]|[]|global|指标搭配|general|误差二阶矩在期望意义下有界。|approved|T1_TopJournal|
|TERM-0147|一致有界|uniformly bounded||[]|[]|global|指标搭配|general|uniformly bounded 表示误差协方差或均方误差在给定条件下全程有统一上界；UUB 进一步表示经过有限时间后进入固定有界邻域。|approved|T1_TopJournal|
|TERM-0148|收敛性|convergence||[]|[]|global|指标搭配|general|估计误差、一致性偏差或优化变量随时间趋于零/邻域的性质。|approved|T1_TopJournal|
|TERM-0149|估计一致性|estimation consistency||[]|[]|global|指标搭配|general|滤波中指定矩阵按半正定序覆盖真实误差协方差或原定义规定的二阶矩，须注明对象。|approved|T1_TopJournal|
|TERM-0150|蒙特卡洛仿真|Monte Carlo simulation||["蒙特卡罗仿真"]|[]|global|指标搭配|general|通过大量随机试验统计 RMSE、通信率和检测率等指标。|approved|T1_TopJournal|
|TERM-0151|计算负担|computational burden||[]|[]|global|指标搭配|general|算法所需计算量、存储量或运行时间。|approved|T1_TopJournal|
|TERM-0152|线性矩阵不等式|linear matrix inequality|LMI|[]|[]|global|指标搭配|general|将稳定性、H∞性能或观测器增益条件写成凸优化约束的形式。|approved|T1_TopJournal|
|TERM-0153|李雅普诺夫函数|Lyapunov function||[]|[]|global|指标搭配|general|用于证明稳定性、收敛性或有界性的能量型函数。|approved|T1_TopJournal|
|TERM-0154|分布式卡尔曼滤波|distributed Kalman filtering|DKF|[]|[]|global|估计融合|general|以卡尔曼滤波为局部估计器并通过邻居通信、一致性或融合准则实现分布式状态估计。|approved|T1_TopJournal|
|TERM-0155|卡尔曼一致性滤波|Kalman-consensus filter|KCF|[]|[]|global|估计融合|general|将卡尔曼更新与一致性项结合，使各节点估计或信息矩阵趋同的分布式滤波结构。|approved|T1_TopJournal|
|TERM-0156|线性最小方差准则|linear minimum variance criterion|LMV|[]|[]|global|估计融合|general|在线性无偏估计约束下最小化估计误差方差/协方差迹的最优加权准则。|approved|T1_TopJournal|
|TERM-0157|状态增广|state augmentation||[]|[]|global|估计融合|general|把时滞状态、有色噪声或未知参数并入增广状态向量，将原系统转化为标准状态空间模型。|approved|T1_TopJournal|
|TERM-0158|估计误差系统|estimation error system||[]|[]|global|估计融合|general|由状态方程与估计器方程相减得到的误差动态系统，是稳定性和有界性证明对象。|approved|T1_TopJournal|
|TERM-0159|互协方差|cross-covariance||["交叉协方差"]|[]|global|估计融合|general|两个局部估计误差之间的协方差，是矩阵加权和精确序贯融合中的关键量。|approved|T1_TopJournal|
|TERM-0160|H∞滤波|H-infinity filtering|H∞ filtering|[]|[]|global|估计融合|general|在噪声能量有界或统计特性不确定时，保证扰动到估计误差的 H∞ 增益上界的鲁棒滤波方法。|approved|T1_TopJournal|
|TERM-0161|滚动时域估计|moving horizon estimation|MHE|[]|[]|global|估计融合|general|在有限时间窗口内利用最新量测反复求解约束优化问题的状态估计方法。|approved|T1_TopJournal|
|TERM-0162|传感器饱和|sensor saturation||[]|[]|global|非理想条件|general|传感器输出受量程限制而出现削顶/饱和，属于常见非线性量测特性。|approved|T1_TopJournal|
|TERM-0163|量化通信|quantized communication||[]|[]|global|通信机制|general|传输前将连续估计、新息或状态映射为有限比特/离散电平，以降低通信负载。|approved|T1_TopJournal|
|TERM-0164|随机链路失效|random link failure(s)||[]|[]|global|非理想条件|general|节点间通信链路随机中断，导致邻居估计或融合信息不可用。|approved|T1_TopJournal|
|TERM-0165|随机发生非线性|randomly occurring nonlinearities||[]|[]|global|非理想条件|general|非线性项受随机序列控制而间歇出现的模型。|reviewed|T4_Candidate|
|TERM-0166|集体一致均匀可观性|collectively uniform observability||[]|[]|global|估计融合|general|所有节点/量测集合在整体上满足均匀可观条件，用于分布式估计稳定性证明。|approved|T1_TopJournal|
|TERM-0167|攻击频率与持续时间约束|constraints on attack frequency and duration||[]|[]|global|安全估计|general|对 DoS 等攻击发生次数、占空比、持续时长或休眠间隔施加的能量/时序限制。|approved|T1_TopJournal|
|TERM-0168|能量约束|energy constraint(s)||[]|[]|global|安全估计|general|干扰、窃听、人工噪声或防御传输受发射功率/电池能量限制。|approved|T1_TopJournal|
|TERM-0169|检测概率|detection probability||[]|[]|global|安全估计|general|攻击发生时检测器成功报警的概率，与漏检概率互补。|approved|T1_TopJournal|
|TERM-0170|新息序列|innovation sequence||[]|[]|global|估计融合|general|逐时刻预测残差构成的序列，可用于攻击检测、滤波修正和统计检验。|approved|T1_TopJournal|
|TERM-0171|连续丢包|consecutive packet dropouts||[]|[]|global|非理想条件|general|多个时刻数据包连续或累计丢失，需用多步预测、补偿器或增广模型处理。|approved|T1_TopJournal|
|TERM-0172|异步相关噪声|asynchronously correlated noises||[]|[]|global|噪声建模|general|过程噪声与量测噪声在相邻/不同时刻相关，区别于同一时刻的同步相关。|reviewed|T4_Candidate|
|TERM-0173|估计误差协方差上界|upper bound of the estimation error covariance||[]|[]|global|指标搭配|general|递推构造的协方差矩阵上界，常通过优化其迹得到滤波增益或触发参数。|approved|T1_TopJournal|
|TERM-0174|自适应事件触发机制|adaptive event-triggering mechanism||[]|[]|global|通信机制|general|阈值或触发参数根据误差、估计性能或网络状态在线调整的事件触发规则。|approved|T1_TopJournal|
|TERM-0175|采样周期|sampling period||[]|[]|global|通信机制|general|相邻采样时刻之间的固定时间长度；离散模型常用 \(T\) 或 \(h\) 表示。|approved|T1_TopJournal|
|TERM-0176|二值触发变量|binary triggering variable||[]|[]|global|通信机制|general|取 0/1 表示本时刻是否触发/传输的决策变量。|reviewed|T4_Candidate|
|TERM-0177|触发矩阵|triggering matrix||[]|[]|global|通信机制|general|触发条件中调节误差权重、通信率和估计性能的正定矩阵。|approved|T1_TopJournal|
|TERM-0178|随机通信协议|stochastic communication protocol||[]|[]|global|通信机制|general|按随机规则决定节点信道访问顺序的协议，可与事件触发机制进行通信率对比。|approved|T1_TopJournal|
|TERM-0179|预测补偿|prediction compensation||[]|[]|global|非理想条件|general|在丢包、时延或 DoS 阻断期间使用模型预测值替代缺失量测/估计。|approved|T1_TopJournal|
|TERM-0180|信干噪比|signal-to-interference-plus-noise ratio|SINR|[]|[]|global|安全估计|general|有用信号功率与干扰加噪声功率之比，用于无线信道质量、窃听概率和功率控制建模。|reviewed|T4_Candidate|
|TERM-0181|秘密共享|secret sharing||[]|[]|global|隐私安全|general|把秘密或状态拆分为多个份额，只有达到授权数量的参与方才能恢复原始信息。|approved|T1_TopJournal|
|TERM-0182|安全多方计算|secure multiparty computation|SMPC/MPC|[]|[]|global|隐私安全|general|多个参与方在不暴露各自私有输入的情况下协同计算约定函数的密码学框架。|approved|T1_TopJournal|
|TERM-0183|混淆电路|garbled circuit||[]|[]|global|隐私安全|general|安全多方计算的经典实现方式之一，以加密电路形式让双方完成函数计算而不暴露输入。|approved|T1_TopJournal|
|TERM-0184|离散对数问题|discrete logarithm problem|DLP|[]|[]|global|密码学|general|ElGamal 等公钥密码体制安全性所依赖的困难问题。|approved|T1_TopJournal|
|TERM-0185|椭圆曲线 ElGamal 加密|elliptic-curve ElGamal encryption||[]|[]|global|密码学|general|在椭圆曲线群上实现的 ElGamal 公钥加密/同态方案。|approved|T1_TopJournal|
|TERM-0186|数字签名|digital signature||[]|[]|global|密码学|general|用于验证消息来源、完整性和抗篡改的密码学机制。|approved|T1_TopJournal|
|TERM-0187|模运算|modular arithmetic||[]|[]|global|密码学|general|Paillier/ElGamal 等体制中密文生成、编码、乘法同态和解密所依赖的整数模运算。|approved|T1_TopJournal|
|TERM-0188|量化误差|quantization error||[]|[]|global|隐私机制|general|连续数值编码、定点化或有限比特量化后产生的近似误差。|approved|T1_TopJournal|
|TERM-0189|隐私保护平均一致性|privacy-preserving average consensus||[]|[]|global|隐私机制|general|在保护节点初值、状态或交互信息的同时实现平均值一致性的方法。|approved|T1_TopJournal|
|TERM-0190|隐私保护分布式经济调度|privacy-preserving distributed economic dispatch||[]|[]|global|分布式优化|general|在不泄露机组成本、出力或用户数据的前提下完成电力系统经济调度。|approved|T1_TopJournal|
|TERM-0191|分布式非凸优化|distributed nonconvex optimization||[]|[]|global|分布式优化|general|目标函数或约束不满足凸性时的多智能体/多节点协同优化问题。|approved|T1_TopJournal|
|TERM-0192|在线分布式优化|online distributed optimization||[]|[]|global|分布式优化|general|代价函数或环境随时间变化，节点边接收信息流边更新决策的优化范式。|approved|T1_TopJournal|
|TERM-0193|动态遗憾|dynamic regret||[]|[]|global|指标搭配|general|在线优化中累计决策相对时变最优解的性能差距；中文论文也使用期望梯度遗憾等具体指标。|approved|T1_TopJournal|
|TERM-0194|估计误差|estimation error||[]|[]|global|估计融合|general|真值与估计值之差，正负号按原定义。|approved|T1_TopJournal|
|TERM-0195|估计性能|estimation performance||[]|[]|global|指标搭配|general|由指定指标评价，可同时涉及精度与收敛速度。|approved|T1_TopJournal|
|TERM-0196|系统状态|system state||[]|[]|global|系统场景|general|刻画系统演化所需的状态变量，区别于输出。|approved|T1_TopJournal|
|TERM-0197|上界|upper bound||[]|[]|global|指标搭配|general|不小于所考察各量的界，未必为上确界。|approved|T1_TopJournal|
|TERM-0198|窃听者|eavesdropper||[]|[]|global|安全估计|general|截获通信信息的实体，主动操作权限需另行说明。|approved|T1_TopJournal|
|TERM-0199|初始状态|initial state||[]|[]|global|系统场景|general|选定起始时刻的状态，与滤波初值分列。|approved|T1_TopJournal|
|TERM-0200|目标跟踪|target tracking||[]|[]|global|系统场景|general|根据量测序列估计目标运动状态。|approved|T1_TopJournal|
|TERM-0201|随机变量|random variable||[]|[]|global|噪声建模|general|在概率空间上定义的可测变量。|approved|T1_TopJournal|
|TERM-0202|状态估计值|state estimate||[]|[]|global|估计融合|general|估计器的输出，区别于估计过程。|approved|T1_TopJournal|
|TERM-0203|下界|lower bound||[]|[]|global|指标搭配|general|不大于所考察各量的界，未必为下确界。|approved|T1_TopJournal|
|TERM-0204|状态估计器|state estimator||[]|[]|global|估计融合|general|根据可用信息生成状态估计值的映射或装置。|approved|T1_TopJournal|
|TERM-0205|稳态|steady state||[]|[]|global|系统场景|general|暂态影响消退后的运行状态，随机情形需说明所指统计量。|approved|T1_TopJournal|
|TERM-0206|优化问题|optimization problem||[]|[]|global|分布式优化|general|在可行域内寻求目标函数的极值。|approved|T1_TopJournal|
|TERM-0207|协方差矩阵|covariance matrix||[]|[]|global|估计融合|general|随机向量中心化后的二阶矩阵。|approved|T1_TopJournal|
|TERM-0208|高斯分布|Gaussian distribution||[]|[]|global|噪声建模|general|由均值和协方差确定的正态分布。|approved|T1_TopJournal|
|TERM-0209|时间步|time step||[]|[]|global|系统场景|general|离散递推的单步，步长需另给。|approved|T1_TopJournal|
|TERM-0210|传感器网络|sensor network||[]|[]|global|系统场景|general|由传感器节点及其通信连接组成，可包括有线网络。|approved|T1_TopJournal|
|TERM-0211|传感器节点|sensor node||[]|[]|global|系统场景|general|执行传感任务的网络节点，区别于邻接关系。|approved|T1_TopJournal|
|TERM-0212|单位矩阵|identity matrix||[]|[]|global|数学基础|general|主对角元均为1、其余元素均为0的方阵。|approved|T1_TopJournal|
|TERM-0213|最小均方误差|minimum mean square error|MMSE|[]|[]|global|指标搭配|general|给定信息和估计器类下可达到的最小均方误差。|approved|T1_TopJournal|
|TERM-0214|通信信道|communication channel||[]|[]|global|通信机制|general|信息传输的物理或抽象通道。|approved|T1_TopJournal|
|TERM-0215|线性系统|linear system||[]|[]|global|系统场景|general|状态演化和输出满足相应线性关系的系统。|approved|T1_TopJournal|
|TERM-0216|远程估计器|remote estimator||[]|[]|global|估计融合|general|在远端利用接收信息进行估计的装置或算法。|approved|T1_TopJournal|
|TERM-0217|传输调度|transmission scheduling||[]|[]|global|通信机制|general|确定传输时机、次序或资源分配的过程。|approved|T1_TopJournal|
|TERM-0218|系统模型|system model||[]|[]|global|系统场景|general|描述系统演化及输入输出关系的数学表示。|approved|T1_TopJournal|
|TERM-0219|分布式估计器|distributed estimator||[]|[]|global|估计融合|general|由多个节点协同实现的估计器。|approved|T1_TopJournal|
|TERM-0220|充分条件|sufficient condition||[]|[]|global|数学基础|general|条件成立可推出结论，逆向推论需另证。|approved|T1_TopJournal|
|TERM-0221|量化|quantization||[]|[]|global|通信机制|general|将输入映射到离散表示值的过程，区别于量化误差。|approved|T1_TopJournal|
|TERM-0222|数据传输|data transmission||[]|[]|global|通信机制|general|数据从发送端向接收端传递的过程。|approved|T1_TopJournal|
|TERM-0223|非线性系统|nonlinear system||[]|[]|global|系统场景|general|含非线性状态演化关系或输出关系的系统。|approved|T1_TopJournal|
|TERM-0224|远程状态估计|remote state estimation||[]|[]|global|估计融合|general|根据远端可获得的信息估计系统状态。|approved|T1_TopJournal|
|TERM-0225|局部信息|local information||[]|[]|global|估计融合|general|单个节点按模型可使用的信息，需注明是否包含邻居消息。|approved|T1_TopJournal|
|TERM-0226|最优解|optimal solution||[]|[]|global|分布式优化|general|在给定可行域内达到目标最优值的解。|approved|T1_TopJournal|
|TERM-0227|高斯噪声|Gaussian noise||[]|[]|global|噪声建模|general|具有高斯统计特性的噪声，白性须另行指定。|approved|T1_TopJournal|
|TERM-0228|加密方案|encryption scheme||[]|[]|global|密码学|general|规定密钥生成、加密和解密过程的方案。|approved|T1_TopJournal|
|TERM-0229|信息融合|information fusion||[]|[]|global|估计融合|general|综合多源信息的过程，可在数据或估计值等层面进行。|approved|T1_TopJournal|
|TERM-0230|敏感信息|sensitive information||[]|[]|global|隐私安全|general|模型指定需要保护的信息，需明确保护对象。|approved|T1_TopJournal|
|TERM-0231|稳定性分析|stability analysis||[]|[]|global|指标搭配|general|基于指定稳定性定义研究系统行为。|approved|T1_TopJournal|
|TERM-0232|无线通信|wireless communication||[]|[]|global|通信机制|general|利用无线信道传递信息。|approved|T1_TopJournal|
|TERM-0233|系统矩阵|system matrix||[]|[]|global|系统场景|general|状态方程中表征系统自身动态的矩阵，须核对原式。|approved|T1_TopJournal|
|TERM-0234|随机向量|random vector||[]|[]|global|噪声建模|general|各分量为随机变量的向量。|approved|T1_TopJournal|
|TERM-0235|数据隐私|data privacy||[]|[]|global|隐私安全|general|数据主体或属性的隐私，须说明所用度量。|approved|T1_TopJournal|
|TERM-0236|目标函数|objective function||[]|[]|global|分布式优化|general|优化中需要极小化或极大化的函数。|approved|T1_TopJournal|
|TERM-0237|时间范围|time horizon||[]|[]|global|系统场景|general|分析、估计或优化所覆盖的时域。|approved|T1_TopJournal|
|TERM-0238|编码方案|coding scheme||[]|[]|global|通信机制|general|规定信息表示与编码映射的方案，不蕴含保密性。|approved|T1_TopJournal|
|TERM-0239|通信代价|communication cost||[]|[]|global|指标搭配|general|按模型计入的通信成本，须说明按次数、比特还是能耗计。|approved|T1_TopJournal|
|TERM-0240|量测矩阵|measurement matrix||[]|[]|global|估计融合|general|线性量测方程中将状态映射到量测空间的矩阵。|approved|T1_TopJournal|
|TERM-0241|信道噪声|channel noise||[]|[]|global|噪声建模|general|由通信信道引入的扰动，区别于传感器量测噪声。|approved|T1_TopJournal|
|TERM-0242|原始量测|raw measurements||[]|[]|global|估计融合|general|未经所述处理的传感器量测。|approved|T1_TopJournal|
|TERM-0243|估计器增益|estimator gain||[]|[]|global|估计融合|general|调节校正量的系数或矩阵，未必是卡尔曼增益。|approved|T1_TopJournal|
|TERM-0244|最小均方误差估计器|MMSE estimator||[]|[]|global|估计融合|general|在指定信息下使均方误差最小的估计器。|approved|T1_TopJournal|
|TERM-0245|数据包|data packet||[]|[]|global|通信机制|general|网络传输的数据单元，计数时需说明分包规则。|approved|T1_TopJournal|
|TERM-0246|数据速率|data rate||[]|[]|global|通信机制|general|单位时间传输的数据量，区别于触发比例。|approved|T1_TopJournal|
|TERM-0247|预测误差|prediction error||[]|[]|global|估计融合|general|真实量与根据先前信息所得预测值之差，符号按原式。|approved|T1_TopJournal|
|TERM-0248|欧几里得范数|Euclidean norm||[]|[]|global|数学基础|general|向量各分量模平方和的平方根。|approved|T1_TopJournal|
|TERM-0249|量测更新|measurement update||[]|[]|global|估计融合|general|利用量测信息修正先验估计的步骤。|approved|T1_TopJournal|
|TERM-0250|对称矩阵|symmetric matrix||[]|[]|global|数学基础|general|等于自身转置的方阵。|approved|T1_TopJournal|
|TERM-0251|收敛速率|convergence rate||[]|[]|global|指标搭配|general|描述序列趋近极限的速度，需指定度量。|approved|T1_TopJournal|
|TERM-0252|协同控制|cooperative control||[]|[]|global|系统场景|general|多个主体通过协调实现共同控制目标。|approved|T1_TopJournal|
|TERM-0253|有限时域|finite horizon||[]|[]|global|系统场景|general|具有有限终点的分析区间，界可依赖区间长度。|approved|T1_TopJournal|
|TERM-0254|互信息|mutual information||[]|[]|global|隐私安全|general|度量两个随机对象统计依赖程度的信息量。|approved|T1_TopJournal|
|TERM-0255|无向图|undirected graph||[]|[]|global|系统场景|general|边无方向的图，权值对称性按原模型核对。|approved|T1_TopJournal|
|TERM-0256|状态空间|state space||[]|[]|global|系统场景|general|系统状态可能取值构成的空间。|approved|T1_TopJournal|
|TERM-0257|对角矩阵|diagonal matrix||[]|[]|global|数学基础|general|非主对角元素均为零的方阵。|approved|T1_TopJournal|
|TERM-0258|条件分布|conditional distribution||[]|[]|global|噪声建模|general|给定事件或信息后随机对象的概率分布。|approved|T1_TopJournal|
|TERM-0259|凸优化|convex optimization||[]|[]|global|分布式优化|general|在凸可行域上极小化凸函数或极大化凹函数。|approved|T1_TopJournal|
|TERM-0260|噪声协方差|noise covariance||[]|[]|global|噪声建模|general|噪声中心化后的协方差，须注明噪声来源。|approved|T1_TopJournal|
|TERM-0261|概率密度函数|probability density function||[]|[]|global|噪声建模|general|相对于给定参考测度的概率密度。|approved|T1_TopJournal|
|TERM-0262|到达概率|arrival probability||[]|[]|global|通信机制|general|指定数据包到达接收端的概率，按发送条件区分。|approved|T1_TopJournal|
|TERM-0263|物理层安全|physical layer security||[]|[]|global|隐私安全|general|利用物理层特性实现所定义的安全目标。|approved|T1_TopJournal|
|TERM-0264|鲁棒性|robustness||[]|[]|global|指标搭配|general|控制系统在指定扰动或不确定性下保持规定性能的性质。征求意见稿02.0834。|approved|T1_TopJournal|
|TERM-0265|一致可观测性|uniform observability||[]|[]|global|估计融合|general|可观测性条件对起始时刻一致成立，集体条件须另述。|approved|T1_TopJournal|
|TERM-0266|重尾噪声|heavy-tailed noise||[]|[]|global|噪声建模|general|分布具有重尾特性的噪声，矩是否存在须依据具体分布。|approved|T1_TopJournal|
|TERM-0267|离群值|outlier||[]|[]|global|非理想条件|general|显著偏离参考数据模式的观测值，不能直接归因为攻击。|approved|T1_TopJournal|
|TERM-0268|一致估计|consistent estimation||[]|[]|global|估计融合|general|样本量增大时估计量按规定方式趋于真值，参见征求意见稿02.0466。|approved|T2_StandardDict|
|TERM-0269|一致性|consensus||[]|[]|global|分布式优化|general|多智能体的指定状态或输出趋同，未必趋于真实状态。|approved|T1_TopJournal|

## 中英高频搭配

|编号|中文首选|英文首选|缩写|中文可选|英文可选|适用范围|领域|语步|定义与边界|状态|evidence_tier|用法|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|COLL-0001|降低通信负担|reduce the communication burden/load||[]|[]|global|高频搭配|abstract|描述事件触发、调度或量化机制的主要目标。|approved|T1_TopJournal|lower communication overhead 若强调协议额外开销。<br>避免中式英语 reduce communication pressure。|
|COLL-0002|平衡通信率与估计性能|trade off communication rate against estimation performance||[]|[]|global|高频搭配|discussion|说明阈值、触发矩阵或调度参数的调节作用。|approved|T1_TopJournal|strike a balance between communication and estimation accuracy。<br>trade-off 作名词时加连字符。|
|COLL-0003|保证估计精度|ensure/guarantee estimation accuracy||[]|[]|global|高频搭配|abstract|描述算法在降通信、丢包或攻击条件下维持精度。|approved|T1_TopJournal|preserve estimation performance 更宽泛。<br>|
|COLL-0004|建立充分条件|establish/derive a sufficient condition||[]|[]|global|高频搭配|theorem|定理中给出保证有界性、收敛性或稳定性的条件。|approved|T1_TopJournal|obtain sufficient conditions in terms of LMIs。<br>provide a theorem 不如 establish a sufficient condition 学术。<br>相关表达（按对象、语法及语境另判，不作同义替换）：sufficient conditions are derived|
|COLL-0005|估计误差协方差有界|the estimation error covariance is bounded||[]|[]|global|高频搭配|theorem|有界性定理的常见主谓搭配。|approved|T1_TopJournal|the boundedness of the estimation error covariance is guaranteed。<br>bounded 后接 above/below 时需说明上界/下界。|
|COLL-0006|在均方意义下有界|be bounded in the mean-square sense||[]|[]|global|高频搭配|theorem|描述随机噪声下误差二阶矩有界。|approved|T1_TopJournal|mean-square boundedness is ensured。<br>不要写 in mean square meaning。<br>相关表达（按对象、语法及语境另判，不作同义替换）：bounded in mean square|
|COLL-0007|与现有方法比较|be compared with existing methods/algorithms||[]|[]|global|高频搭配|simulation|仿真部分说明基线算法和比较维度。|approved|T1_TopJournal|benchmark against state-of-the-art methods。<br>compare to 常含比喻；论文比较优先 compare with。<br>相关表达（按对象、语法及语境另判，不作同义替换）：compared with existing methods|
|COLL-0008|仿真结果表明|Simulation results show/demonstrate that ...||[]|[]|global|高频搭配|simulation|结论段或仿真段高频句式。|approved|T1_TopJournal|Numerical examples illustrate ... 更偏数值算例。<br>避免反复使用 very good 等主观口语评价。|
|COLL-0009|验证所提算法的有效性|verify/demonstrate the effectiveness of the proposed algorithm||[]|[]|global|高频搭配|simulation|仿真或实验结论固定表达。|approved|T1_TopJournal|validate the proposed algorithm through experiments。<br>effectiveness 指有效性；efficiency 指效率，不能混用。|
|COLL-0010|满足假设条件|satisfy the assumption(s)||["满足假设"]|[]|global|高频搭配|theorem|定理证明前说明系统噪声、可观性或初始条件假设成立。|approved|T1_TopJournal|meet the assumptions 也可。<br>assumption 是假设；hypothesis 在统计检验中为假说。|
|COLL-0011|服从高斯分布|follow a Gaussian distribution||[]|[]|global|高频搭配|model|描述噪声或初始状态分布。|approved|T1_TopJournal|be Gaussian distributed。<br>不要写 obey Gaussian distribution。|
|COLL-0012|相互独立且与……不相关|be mutually independent and uncorrelated with ...||[]|[]|global|高频搭配|model|说明噪声序列、初始估计和随机变量之间的统计关系。|reviewed|T4_Candidate|independent of 强调独立性；uncorrelated with 仅指不相关。<br>独立通常蕴含不相关，但不相关不蕴含独立（非高斯情形）。|
|COLL-0013|向传输信息注入噪声|inject noise into transmitted information||[]|[]|global|高频搭配|model|差分隐私或人工噪声方案的常用表达。|approved|T1_TopJournal|add noise to the shared data。<br>inject 比 add 更能体现主动注入和攻击/防护机制。<br>相关表达（按对象、语法及语境另判，不作同义替换）：注入噪声来掩盖传输信息|
|COLL-0014|加密状态/量测信息|encrypt state/measurement information||[]|[]|global|高频搭配|model|密码学防护方案的基本动宾搭配。|approved|T1_TopJournal|perform encryption on ... 较冗余。<br><br>相关表达（按对象、语法及语境另判，不作同义替换）：加密己方状态信息|
|COLL-0015|抵御窃听攻击|resist eavesdropping attacks||[]|[]|global|高频搭配|abstract|说明加密、编码或人工噪声机制的安全目标。|approved|T1_TopJournal|prevent eavesdropping 语气过强；密码方案通常降低截获后可推断性。<br>若只使窃听者误差增大，不应声称完全杜绝窃听。<br>相关表达（按对象、语法及语境另判，不作同义替换）：抵御窃听|
|COLL-0016|融合局部估计|fuse local estimates||[]|[]|global|高频搭配|model|CI、矩阵加权或序贯融合算法的核心动作。|approved|T1_TopJournal|combine local estimates via CI。<br>fuse 是融合；merge 更偏数据/文件合并。|
|COLL-0017|采用协方差交叉融合技术|employ/adopt the covariance intersection fusion technique||[]|[]|global|高频搭配|model|说明未知互协方差时的融合方法选择。|approved|T1_TopJournal|use CI fusion to ...<br><br>相关表达（按对象、语法及语境另判，不作同义替换）：采用协方差交叉融合算法|
|COLL-0018|处理随机时延和丢包|cope with/handle random delays and packet dropouts||[]|[]|global|高频搭配|intro|非理想网络估计问题的常用表达。|approved|T1_TopJournal|compensate for delays and losses 强调补偿。<br>处理时延可用 compensate for，不只是 solve。|
|COLL-0019|降低触发次数|reduce the number of triggering events||["减少触发次数"]|[]|global|高频搭配|simulation|事件触发机制的直接效果表述。|approved|T1_TopJournal|reduce triggering frequency。<br>trigger frequency 与 communication rate 需按定义选择。|
|COLL-0020|在攻击下维持估计性能|maintain estimation performance under attacks||[]|[]|global|高频搭配|discussion|安全/弹性估计论文的问题目标。|reviewed|T4_Candidate|ensure acceptable estimation accuracy in the presence of attacks。<br>under attack 与 in the presence of attacks 均可，后者更书面。|
|COLL-0021|研究…问题|we study||[]|[]|global|高频搭配|abstract|用于表达“研究…问题”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|摘要首句用名词短语指明估计对象与信息约束。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we study the problem of [X]|
|COLL-0022|提出…|we propose||[]|[]|global|高频搭配|abstract|用于表达“提出…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|区分所提方法与实现该方法的具体设计。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we propose [X] by designing [Y]|
|COLL-0023|设计并开发…|we develop||[]|[]|global|高频搭配|abstract|用于表达“设计并开发…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|明确所构造的估计器及其依赖的聚合方法。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we develop [X] using [Y]|
|COLL-0024|推导…|we derive||[]|[]|global|高频搭配|abstract|用于表达“推导…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|用于给出显式表达式，只有数值结果时不用 derive。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we derive formulas for [X]|
|COLL-0025|表明…|we show that||[]|[]|global|高频搭配|abstract|用于表达“表明…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|给出成立条件和已证明的性质，仿真观察另述。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we show that [X] achieves [Y]|
|COLL-0026|保护…的隐私|protect the privacy of||[]|[]|global|高频搭配|abstract|用于表达“保护…的隐私”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0027|本文旨在解决…|this paper addresses||[]|[]|global|高频搭配|abstract|用于表达“本文旨在解决…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|先指出具体问题，再限定系统类型。<br>相关表达（按对象、语法及语境另判，不作同义替换）：this paper addresses [X] in [Y]|
|COLL-0028|提出…以…|is proposed to||[]|[]|global|高频搭配|abstract|用于表达“提出…以…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0029|考察…|we investigate||[]|[]|global|高频搭配|abstract|用于表达“考察…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|明确自变量和指标，勿把相关性写成因果性。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we investigate how [X] affects [Y]|
|COLL-0030|给出…|we present||[]|[]|global|高频搭配|abstract|用于表达“给出…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|在章节导语中点明待证的结论。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we present the proofs of [X]|
|COLL-0031|广泛用于…|widely used||[]|[]|global|高频搭配|intro|用于表达“广泛用于…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|说明用途并列举代表性来源。<br>相关表达（按对象、语法及语境另判，不作同义替换）：[X] is widely used for [Y]|
|COLL-0032|引起…关注|have attracted||[]|[]|global|高频搭配|intro|用于表达“引起…关注”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|主语用复数，说明关注原因并给出文献。<br>相关表达（按对象、语法及语境另判，不作同义替换）：[X] have attracted attention because [Y]|
|COLL-0033|已有文献中|in the literature||[]|[]|global|高频搭配|intro|用于表达“已有文献中”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|紧接具体研究和适用条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：[X] has been investigated in the literature|
|COLL-0034|受…启发|motivated by||[]|[]|global|高频搭配|intro|用于表达“受…启发”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|明确已有结果与当前问题之间的联系。<br>相关表达（按对象、语法及语境另判，不作同义替换）：motivated by [X], we consider [Y]|
|COLL-0035|与…不同|in contrast to||[]|[]|global|高频搭配|intro|用于表达“与…不同”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0036|在实践中|in practice||[]|[]|global|高频搭配|intro|用于表达“在实践中”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|指出信息在哪个节点不可得。<br>相关表达（按对象、语法及语境另判，不作同义替换）：in practice, [X] is unavailable to [Y]|
|COLL-0037|易受…影响|vulnerable to||[]|[]|global|高频搭配|intro|用于表达“易受…影响”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0038|现有方法|existing methods||[]|[]|global|高频搭配|intro|用于表达“现有方法”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|限定文献范围并标明共同假设。<br>相关表达（按对象、语法及语境另判，不作同义替换）：existing methods rely on [X]|
|COLL-0039|为克服…|to overcome||[]|[]|global|高频搭配|intro|用于表达“为克服…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|写明设计要解决的具体限制。<br>相关表达（按对象、语法及语境另判，不作同义替换）：to overcome [X], we design [Y]|
|COLL-0040|主要贡献|main contributions||[]|[]|global|高频搭配|intro|用于表达“主要贡献”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0041|已有研究涉及…|has been studied||[]|[]|global|高频搭配|intro|用于表达“已有研究涉及…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0042|独立于…|independent of||[]|[]|global|高频搭配|model|用于表达“独立于…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0043|假设…|we assume that||[]|[]|global|高频搭配|model|用于表达“假设…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0044|记为…|is denoted by||[]|[]|global|高频搭配|model|用于表达“记为…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0045|在每个时刻|at each time step||[]|[]|global|高频搭配|model|用于表达“在每个时刻”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0046|受…约束|subject to||[]|[]|global|高频搭配|model|用于表达“受…约束”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0047|在存在…时|in the presence of||[]|[]|global|高频搭配|model|用于表达“在存在…时”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0048|由…给出|is given by||[]|[]|global|高频搭配|model|用于表达“由…给出”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0049|零均值高斯|zero-mean Gaussian||[]|[]|global|高频搭配|model|用于表达“零均值高斯”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0050|分别记为…|are denoted by …, respectively||[]|[]|global|高频搭配|model|用于表达“分别记为…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0051|为简便起见|for simplicity||[]|[]|global|高频搭配|model|用于表达“为简便起见”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|仅用于记号简化，改变模型时须另列假设。<br>相关表达（按对象、语法及语境另判，不作同义替换）：for simplicity, let [X] denote [Y]|
|COLL-0052|…的目标|the objective of||[]|[]|global|高频搭配|model|用于表达“…的目标”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0053|定义…|we define||[]|[]|global|高频搭配|model|用于表达“定义…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0054|估计系统状态|estimate the system state||[]|[]|global|高频搭配|model|用于表达“估计系统状态”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0055|当且仅当|if and only if||[]|[]|global|高频搭配|theorem|用于表达“当且仅当”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0056|有界|is bounded||[]|[]|global|高频搭配|theorem|用于表达“有界”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0057|保持一致有界|remains uniformly bounded||[]|[]|global|高频搭配|theorem|用于表达“保持一致有界”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0058|收敛到…|converges to||[]|[]|global|高频搭配|theorem|用于表达“收敛到…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0059|存在…使得…|there exist||[]|[]|global|高频搭配|theorem|用于表达“存在…使得…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|注明常数是否独立于时间和初始条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：there exist positive constants [X] such that [Y]|
|COLL-0060|正定|is positive definite||[]|[]|global|高频搭配|theorem|用于表达“正定”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0061|等价于…|is equivalent to||[]|[]|global|高频搭配|theorem|用于表达“等价于…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0062|…的一个上界|an upper bound on||[]|[]|global|高频搭配|theorem|用于表达“…的一个上界”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0063|一个下界|a lower bound||[]|[]|global|高频搭配|theorem|用于表达“一个下界”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0064|充分必要的|necessary and sufficient||[]|[]|global|高频搭配|theorem|用于表达“充分必要的”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0065|保证…|ensures that||[]|[]|global|高频搭配|theorem|用于表达“保证…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0066|下述定理|the following theorem||[]|[]|global|高频搭配|theorem|用于表达“下述定理”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0067|下述引理|the following lemma||[]|[]|global|高频搭配|theorem|用于表达“下述引理”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0068|得到…|we obtain||[]|[]|global|高频搭配|proof|用于表达“得到…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|写明推导所用引理和前提。<br>相关表达（按对象、语法及语境另判，不作同义替换）：we obtain [X] by applying [Y]|
|COLL-0069|通过取…|by taking||[]|[]|global|高频搭配|proof|用于表达“通过取…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|注明条件信息集，先核对可积性。<br>相关表达（按对象、语法及语境另判，不作同义替换）：by taking expectations of [X]|
|COLL-0070|由此推出…|this implies that||[]|[]|global|高频搭配|proof|用于表达“由此推出…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0071|可据此断定…|we conclude that||[]|[]|global|高频搭配|proof|用于表达“可据此断定…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0072|…的证明|the proof of||[]|[]|global|高频搭配|proof|用于表达“…的证明”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0073|为证明…|to prove that||[]|[]|global|高频搭配|proof|用于表达“为证明…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0074|由…得到|is obtained by||[]|[]|global|高频搭配|proof|用于表达“由…得到”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0075|在此情形下|in this case||[]|[]|global|高频搭配|proof|用于表达“在此情形下”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|指明退化条件及其对应的特例。<br>相关表达（按对象、语法及语境另判，不作同义替换）：in this case, [X] reduces to [Y]|
|COLL-0076|可求得…|can be obtained||[]|[]|global|高频搭配|proof|用于表达“可求得…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|交代代入或消元所用的关系。<br>相关表达（按对象、语法及语境另判，不作同义替换）：[X] can be obtained from [Y]|
|COLL-0077|证明…|we prove that||[]|[]|global|高频搭配|proof|用于表达“证明…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0078|如…所示|as shown in||[]|[]|global|高频搭配|simulation|用于表达“如…所示”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|图号后给出可观察趋势，并注明比较区间。<br>相关表达（按对象、语法及语境另判，不作同义替换）：as shown in Fig. [X], [Y] decreases|
|COLL-0079|列于…|are shown in||[]|[]|global|高频搭配|simulation|用于表达“列于…”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|复数主语指多组结果，单一曲线用 is shown。<br>相关表达（按对象、语法及语境另判，不作同义替换）：the results of [X] are shown in Fig. [Y]|
|COLL-0080|蒙特卡洛仿真试验|Monte Carlo simulations||[]|[]|global|高频搭配|simulation|用于表达“蒙特卡洛仿真试验”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0081|数值仿真|numerical simulations||[]|[]|global|高频搭配|simulation|用于表达“数值仿真”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0082|与…相比|compared with||[]|[]|global|高频搭配|simulation|用于表达“与…相比”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|保证主语和比较对象同类，并统一统计时域。<br>相关表达（按对象、语法及语境另判，不作同义替换）：compared with [X], [Y] requires fewer transmissions|
|COLL-0083|就…而言|in terms of||[]|[]|global|高频搭配|simulation|用于表达“就…而言”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|给出指标定义与统计口径。<br>相关表达（按对象、语法及语境另判，不作同义替换）：evaluate [X] in terms of [Y]|
|COLL-0084|…的影响|the impact of||[]|[]|global|高频搭配|simulation|用于表达“…的影响”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0085|仿真算例|simulation example||[]|[]|global|高频搭配|simulation|用于表达“仿真算例”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0086|所提…的性能|performance of the proposed||[]|[]|global|高频搭配|simulation|用于表达“所提…的性能”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|说明基线、误差指标和通信条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：evaluate the performance of the proposed estimator|
|COLL-0087|在没有…时|in the absence of||[]|[]|global|高频搭配|simulation|用于表达“在没有…时”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0088|数值算例|numerical examples||[]|[]|global|高频搭配|simulation|用于表达“数值算例”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0089|以…为代价|at the cost of||[]|[]|global|高频搭配|discussion|用于表达“以…为代价”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0090|后续研究|future work||[]|[]|global|高频搭配|discussion|用于表达“后续研究”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|仅用于尚未完成的具体问题。<br>相关表达（按对象、语法及语境另判，不作同义替换）：future work will focus on [X]|
|COLL-0091|另一方面|on the other hand||[]|[]|global|高频搭配|discussion|用于表达“另一方面”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|与前句形成明确对照，避免孤立使用。<br>相关表达（按对象、语法及语境另判，不作同义替换）：on the other hand, [X] increases|
|COLL-0092|相比之下|in contrast||[]|[]|global|高频搭配|discussion|用于表达“相比之下”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|对照前述方法，明确省去的条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：in contrast, [X] requires no [Y]|
|COLL-0093|计算复杂度|computational complexity||[]|[]|global|高频搭配|discussion|用于表达“计算复杂度”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0094|特别地|in particular||[]|[]|global|高频搭配|discussion|用于表达“特别地”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|标出一般结论的特例及成立条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：in particular, [X] reduces to [Y] when [Z]|
|COLL-0095|因此|as a result||[]|[]|global|高频搭配|discussion|用于表达“因此”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|紧接足以推出该界的条件或不等式。<br>相关表达（按对象、语法及语境另判，不作同义替换）：as a result, [X] is bounded by [Y]|
|COLL-0096|…与…之间的权衡|trade-off between||[]|[]|global|高频搭配|discussion|用于表达“…与…之间的权衡”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0097|在实际应用中|in practical applications||[]|[]|global|高频搭配|discussion|用于表达“在实际应用中”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|COLL-0098|受…困扰|suffer from||[]|[]|global|高频搭配|discussion|用于表达“受…困扰”。按所接对象补全动词宾语或相关条件。|approved|T1_TopJournal|说明具体限制及其发生条件。<br>相关表达（按对象、语法及语境另判，不作同义替换）：[X] may suffer from [Y]|

## 七大语步句式库

|编号|中文首选|英文首选|缩写|中文可选|英文可选|适用范围|领域|语步|定义与边界|状态|evidence_tier|用法|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|PHR-0001|本文研究[X]。|We study [X].||["本文考察[X]。", "研究对象为[X]。"]|["This paper examines [X].", "Our focus is [X]."]|global|语步句式|abstract|句式功能为“本文研究[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|摘要首句用名词短语指明估计对象与信息约束。|
|PHR-0002|本文提出[X]。|We propose [X].||["本文给出[X]。", "所提方法为[X]。"]|["This paper presents [X].", "We introduce [X]."]|global|语步句式|abstract|句式功能为“本文提出[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|区分所提方法与实现该方法的具体设计。|
|PHR-0003|针对[X]设计了[Y]。|We develop [Y] for [X].||["为解决[X]，本文设计[Y]。", "本文为[X]构建了[Y]。"]|["We design [Y] to address [X].", "To address [X], we develop [Y]."]|global|语步句式|abstract|句式功能为“针对[X]设计了[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|明确所构造的估计器及其依赖的聚合方法。|
|PHR-0004|本文讨论[X]问题。|This paper addresses [X].||["本文围绕[X]展开研究。", "本文所研究的问题为[X]。"]|["We consider the problem of [X].", "This study concerns [X]."]|global|语步句式|abstract|句式功能为“本文讨论[X]问题”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|先指出具体问题，再限定系统类型。|
|PHR-0005|本文推导出[X]。|We derive [X].||["经推导得到[X]。", "本文给出[X]的推导。"]|["A derivation of [X] is given.", "This paper derives [X]."]|global|语步句式|abstract|句式功能为“本文推导出[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|用于给出显式表达式，只有数值结果时不用 derive。|
|PHR-0006|本文表明，[X]。|We show that [X].||["分析表明，[X]。", "由分析可知，[X]。"]|["Our analysis shows that [X].", "The analysis establishes that [X]."]|global|语步句式|abstract|句式功能为“本文表明，[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|给出成立条件和已证明的性质，仿真观察另述。|
|PHR-0007|本文考察[X]对[Y]的影响。|We investigate the effect of [X] on [Y].||["本文分析[X]如何影响[Y]。", "研究了[X]对[Y]的作用。"]|["We examine how [X] affects [Y].", "This paper studies the impact of [X] on [Y]."]|global|语步句式|abstract|句式功能为“本文考察[X]对[Y]的影响”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0008|为实现[X]，提出[Y]。|We propose [Y] to achieve [X].||["本文提出[Y]以实现[X]。", "所提[Y]旨在实现[X]。"]|["To achieve [X], we propose [Y].", "[Y] is proposed to achieve [X]."]|global|语步句式|abstract|句式功能为“为实现[X]，提出[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0009|推导得到[X]的上界。|An upper bound on [X] is derived.||["本文导出[X]的一个上界。", "经推导可得[X]的上界。"]|["We derive an upper bound for [X].", "Our analysis yields an upper bound on [X]."]|global|语步句式|abstract|句式功能为“推导得到[X]的上界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0010|采用[X]保护[Y]的隐私。|We use [X] to protect the privacy of [Y].||["本文利用[X]保护[Y]的隐私。", "为保护[Y]的隐私，本文采用[X]。"]|["To protect the privacy of [Y], we use [X].", "[X] is used to safeguard the privacy of [Y]."]|global|语步句式|abstract|句式功能为“采用[X]保护[Y]的隐私”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0011|本文给出[X]的解。|We present a solution to [X].||["针对[X]给出一种解法。", "本文给出了求解[X]的方法。"]|["This paper gives a solution to [X].", "We show how to solve [X]."]|global|语步句式|abstract|句式功能为“本文给出[X]的解”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0012|仿真结果表明，[X]。|Simulation results show that [X].||["由仿真结果可见，[X]。", "数值仿真显示，[X]。"]|["Our simulations indicate that [X].", "Numerical results suggest that [X]."]|global|语步句式|abstract|句式功能为“仿真结果表明，[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0013|本文给出保证[X]的充分条件。|We give sufficient conditions for [X].||["本文建立了[X]成立的充分条件。", "分析给出了[X]的充分条件。"]|["We establish sufficient conditions for [X].", "Our analysis yields sufficient conditions for [X]."]|global|语步句式|abstract|句式功能为“本文给出保证[X]的充分条件”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0014|设计[X]以降低[Y]。|[X] is designed to reduce [Y].||["为降低[Y]，设计了[X]。", "所设计的[X]旨在降低[Y]。"]|["We design [X] to reduce [Y].", "The aim of [X] is to reduce [Y]."]|global|语步句式|abstract|句式功能为“设计[X]以降低[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0015|通过数值算例说明[X]。|Numerical examples illustrate [X].||["本文以数值算例展示[X]。", "数值算例给出了[X]的示例。"]|["We illustrate [X] through numerical examples.", "We use numerical examples to illustrate [X]."]|global|语步句式|abstract|句式功能为“通过数值算例说明[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0016|[X]广泛用于[Y]。|[X] is widely used in [Y].||["[X]在[Y]中得到广泛应用。", "[Y]中广泛采用[X]。"]|["[X] has found widespread use in [Y].", "The use of [X] is widespread in [Y]."]|global|语步句式|intro|句式功能为“[X]广泛用于[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0017|[X]和[Y]受到广泛关注。|[X] and [Y] have attracted considerable attention.||["[X]和[Y]引起了广泛关注。", "已有大量研究关注[X]和[Y]。"]|["Much attention has been devoted to [X] and [Y].", "[X] and [Y] have been studied extensively."]|global|语步句式|intro|句式功能为“[X]和[Y]受到广泛关注”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0018|已有文献研究了[X]。|[X] has been studied in the literature.||["现有研究涉及[X]。", "文献中已对[X]展开研究。"]|["Previous studies have examined [X].", "Prior work has addressed [X]."]|global|语步句式|intro|句式功能为“已有文献研究了[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0019|受[X]启发，本文研究[Y]。|Motivated by [X], we study [Y].||["基于[X]，本文考察[Y]。", "[X]促使本文进一步研究[Y]。"]|["[X] motivates our study of [Y].", "We investigate [Y] in light of [X]."]|global|语步句式|intro|句式功能为“受[X]启发，本文研究[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0020|与[X]不同，[Y]要求[Z]。|In contrast to [X], [Y] requires [Z].||["[Y]与[X]的区别在于前者要求[Z]而后者无此要求。", "[Y]需要[Z]，[X]则无此要求。"]|["Unlike [X], [Y] requires [Z].", "[Y] requires [Z], whereas [X] does not."]|global|语步句式|intro|句式功能为“与[X]不同，[Y]要求[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0021|实际应用中，[X]可能不可得。|In practice, [X] may be unavailable.||["实际中未必能获得[X]。", "实际条件下，[X]可能无法获取。"]|["[X] need not be available in practice.", "It may be difficult to obtain [X] in practice."]|global|语步句式|intro|句式功能为“实际应用中，[X]可能不可得”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0022|[X]易受[Y]攻击。|[X] is vulnerable to [Y] attacks.||["[Y]攻击可威胁[X]。", "[X]面临[Y]攻击的风险。"]|["[Y] attacks pose a threat to [X].", "[X] is susceptible to [Y] attacks."]|global|语步句式|intro|句式功能为“[X]易受[Y]攻击”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0023|现有方法通常要求[X]。|Existing methods typically require [X].||["已有方法多以[X]为前提。", "多数现有方法依赖[X]。"]|["Most existing methods rely on [X].", "[X] is a common requirement of existing methods."]|global|语步句式|intro|句式功能为“现有方法通常要求[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0024|为克服[X]，本文引入[Y]。|To overcome [X], we introduce [Y].||["本文引入[Y]以克服[X]。", "针对[X]这一局限，本文引入[Y]。"]|["We introduce [Y] to address [X].", "To remedy [X], we introduce [Y]."]|global|语步句式|intro|句式功能为“为克服[X]，本文引入[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0025|本文的主要贡献为[X]和[Y]。|The main contributions are [X] and [Y].||["本文主要贡献有两项，即[X]和[Y]。", "[X]和[Y]构成本文的主要贡献。"]|["This paper makes two main contributions, [X] and [Y].", "[X] and [Y] are our principal contributions."]|global|语步句式|intro|句式功能为“本文的主要贡献为[X]和[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0026|已有工作侧重于[X]。|Previous work has focused on [X].||["以往研究主要关注[X]。", "[X]是前期研究的重点。"]|["Earlier studies concentrated on [X].", "[X] has been the focus of prior research."]|global|语步句式|intro|句式功能为“已有工作侧重于[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0027|借鉴[X]，本文提出[Y]。|Inspired by [X], we propose [Y].||["受[X]启发，本文提出[Y]。", "本文借鉴[X]提出了[Y]。"]|["Drawing on [X], we propose [Y].", "[X] inspires our proposal of [Y]."]|global|语步句式|intro|句式功能为“借鉴[X]，本文提出[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0028|近年来，[X]得到广泛研究。|In recent years, [X] has been studied extensively.||["近年已有大量工作研究[X]。", "近年来，研究者广泛关注[X]。"]|["Recent studies have devoted considerable attention to [X].", "[X] has received considerable attention in recent years."]|global|语步句式|intro|句式功能为“近年来，[X]得到广泛研究”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0029|已有研究考察了[X]情形下的[Y]。|[Y] has been studied under [X].||["在[X]条件下，[Y]已有相关研究。", "文献已涉及[X]条件下的[Y]。"]|["Prior work has examined [Y] under [X].", "Earlier studies considered [Y] under [X]."]|global|语步句式|intro|句式功能为“已有研究考察了[X]情形下的[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0030|针对这一问题，本文采用[X]。|To address this problem, we use [X].||["为解决该问题，本文采用[X]。", "本文采用[X]处理这一问题。"]|["We use [X] to tackle this problem.", "Our approach to this problem uses [X]."]|global|语步句式|intro|句式功能为“针对这一问题，本文采用[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0031|考虑如下[X]。|We consider the following [X].||["现考虑以下[X]。", "研究对象为如下[X]。"]|["Consider the following [X].", "Our model takes the form of the following [X]."]|global|语步句式|model|句式功能为“考虑如下[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0032|假设[X]。|We assume that [X].||["本文假定[X]。", "下文假设[X]。"]|["Suppose that [X].", "It is assumed that [X]."]|global|语步句式|model|句式功能为“假设[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0033|以[Y]表示[X]。|[X] is denoted by [Y].||["记[X]为[Y]。", "用[Y]代表[X]。"]|["Let [Y] denote [X].", "We write [Y] for [X]."]|global|语步句式|model|句式功能为“以[Y]表示[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0034|定义[X]为[Y]。|We define [X] as [Y].||["令[X]等于[Y]。", "将[Y]定义为[X]的值。"]|["Let [X] be [Y].", "Set [X] equal to [Y]."]|global|语步句式|model|句式功能为“定义[X]为[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0035|[X]与[Y]相互独立。|[X] is independent of [Y].||["[X]和[Y]独立。", "[Y]与[X]相互独立。"]|["[X] and [Y] are independent.", "[Y] is independent of [X]."]|global|语步句式|model|句式功能为“[X]与[Y]相互独立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0036|每个时刻均更新[X]。|We update [X] at each time step.||["每一步均对[X]进行更新。", "逐时刻更新[X]。"]|["[X] is updated at every time step.", "At each step, we update [X]."]|global|语步句式|model|句式功能为“每个时刻均更新[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0037|[X]需满足约束[Y]。|[X] is subject to the constraint [Y].||["对[X]施加约束[Y]。", "以[Y]为[X]的约束。"]|["We impose the constraint [Y] on [X].", "[X] must satisfy the constraint [Y]."]|global|语步句式|model|句式功能为“[X]需满足约束[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0038|考虑存在[Y]时的[X]。|We consider [X] in the presence of [Y].||["在存在[Y]的情况下考察[X]。", "研究[Y]存在时的[X]。"]|["We study [X] when [Y] is present.", "Our model describes [X] in the presence of [Y]."]|global|语步句式|model|句式功能为“考虑存在[Y]时的[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0039|[X]由式[Y]给出。|[X] is given by equation [Y].||["式[Y]给出了[X]。", "[X]的表达式见式[Y]。"]|["Equation [Y] specifies [X].", "The expression for [X] appears in equation [Y]."]|global|语步句式|model|句式功能为“[X]由式[Y]给出”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0040|[X]为零均值高斯噪声。|[X] is zero-mean Gaussian noise.||["[X]服从均值为零的高斯分布且表示噪声。", "噪声[X]服从零均值高斯分布。"]|["The noise [X] is Gaussian with zero mean.", "[X] denotes Gaussian noise with mean zero."]|global|语步句式|model|句式功能为“[X]为零均值高斯噪声”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0041|以[Z]分别表示[X]和[Y]。|[X] and [Y] are denoted by [Z], respectively.||["[X]和[Y]分别记为[Z]。", "用[Z]依次表示[X]和[Y]。"]|["We denote [X] and [Y] by [Z], respectively.", "Let [Z] denote [X] and [Y], respectively."]|global|语步句式|model|句式功能为“以[Z]分别表示[X]和[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0042|为简化记号，令[X]为[Y]。|For simplicity, we write [Y] for [X].||["为书写简便，将[X]记作[Y]。", "下文将[X]简记为[Y]。"]|["To simplify notation, we denote [X] by [Y].", "We abbreviate [X] as [Y]."]|global|语步句式|model|句式功能为“为简化记号，令[X]为[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0043|[X]的目标是使[Y]最小。|The objective of [X] is to minimize [Y].||["[X]以最小化[Y]为目标。", "在[X]中，目标为最小化[Y]。"]|["[X] aims to minimize [Y].", "Minimizing [Y] is the objective of [X]."]|global|语步句式|model|句式功能为“[X]的目标是使[Y]最小”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0044|假定[X]为常数。|[X] is assumed to be constant.||["设[X]为常数。", "假设[X]取常值。"]|["We assume that [X] is constant.", "Let [X] be a constant."]|global|语步句式|model|句式功能为“假定[X]为常数”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0045|用[X]估计[Y]。|[X] is used to estimate [Y].||["采用[X]对[Y]进行估计。", "[Y]由[X]估计。"]|["We estimate [Y] using [X].", "We use [X] to estimate [Y]."]|global|语步句式|model|句式功能为“用[X]估计[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0046|[X]成立当且仅当[Y]成立。|[X] holds if and only if [Y] holds.||["[Y]成立是[X]成立的充要条件。", "[X]与[Y]等价。"]|["[Y] is necessary and sufficient for [X].", "[X] and [Y] are equivalent."]|global|语步句式|theorem|句式功能为“[X]成立当且仅当[Y]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0047|若[X]成立，则[Y]有界。|If [X] holds, [Y] is bounded.||["在条件[X]下，[Y]有界。", "条件[X]保证[Y]有界。"]|["Under [X], [Y] is bounded.", "[X] ensures the boundedness of [Y]."]|global|语步句式|theorem|句式功能为“若[X]成立，则[Y]有界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0048|若[X]成立，则[Y]一致有界。|If [X] holds, [Y] is uniformly bounded.||["在[X]条件下，[Y]一致有界。", "[X]保证[Y]的一致有界性。"]|["Under [X], [Y] remains uniformly bounded.", "[X] guarantees uniform boundedness of [Y]."]|global|语步句式|theorem|句式功能为“若[X]成立，则[Y]一致有界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0049|若[X]成立，则[Y]收敛到[Z]。|If [X] holds, [Y] converges to [Z].||["在[X]条件下，[Y]趋于[Z]。", "[X]保证[Y]收敛至[Z]。"]|["Under [X], [Y] tends to [Z].", "[X] ensures convergence of [Y] to [Z]."]|global|语步句式|theorem|句式功能为“若[X]成立，则[Y]收敛到[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0050|存在常数[X]和[Y]使[Z]成立。|There exist constants [X] and [Y] such that [Z] holds.||["可取常数[X]和[Y]使得[Z]成立。", "对某些常数[X]和[Y]，[Z]成立。"]|["For some constants [X] and [Y], [Z] holds.", "Constants [X] and [Y] can be chosen so that [Z] holds."]|global|语步句式|theorem|句式功能为“存在常数[X]和[Y]使[Z]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0051|若[X]成立，则矩阵[Y]正定。|If [X] holds, the matrix [Y] is positive definite.||["在条件[X]下，[Y]为正定矩阵。", "[X]保证矩阵[Y]的正定性。"]|["Under [X], [Y] is a positive definite matrix.", "[X] ensures positive definiteness of the matrix [Y]."]|global|语步句式|theorem|句式功能为“若[X]成立，则矩阵[Y]正定”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0052|在[X]条件下，[Y]等价于[Z]。|Under [X], [Y] is equivalent to [Z].||["若[X]成立，则[Y]与[Z]等价。", "在[X]条件下，[Y]与[Z]互为充要条件。"]|["If [X] holds, [Y] and [Z] are equivalent.", "Given [X], [Y] holds if and only if [Z] holds."]|global|语步句式|theorem|句式功能为“在[X]条件下，[Y]等价于[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0053|[X]是[Y]的一个上界。|[X] is an upper bound on [Y].||["[Y]以[X]为上界。", "[Y]不超过[X]。"]|["[Y] is bounded above by [X].", "[Y] does not exceed [X]."]|global|语步句式|theorem|句式功能为“[X]是[Y]的一个上界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0054|[X]是[Y]的一个下界。|[X] is a lower bound for [Y].||["[Y]以[X]为下界。", "[Y]不小于[X]。"]|["[Y] is bounded below by [X].", "[Y] is at least [X]."]|global|语步句式|theorem|句式功能为“[X]是[Y]的一个下界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0055|[X]是[Y]存在的充要条件。|[X] is necessary and sufficient for the existence of [Y].||["当且仅当[X]成立时，[Y]存在。", "[Y]存在当且仅当[X]成立。"]|["[Y] exists if and only if [X] holds.", "The existence of [Y] is equivalent to [X]."]|global|语步句式|theorem|句式功能为“[X]是[Y]存在的充要条件”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0056|条件[X]保证[Y]成立。|Condition [X] ensures that [Y] holds.||["若满足条件[X]，则[Y]成立。", "[Y]在条件[X]下成立。"]|["If condition [X] is met, [Y] holds.", "[Y] holds under condition [X]."]|global|语步句式|theorem|句式功能为“条件[X]保证[Y]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0057|[X]和[Y]均有界。|Both [X] and [Y] are bounded.||["[X]与[Y]各自有界。", "[X]有界且[Y]有界。"]|["[X] and [Y] are each bounded.", "[X] is bounded and so is [Y]."]|global|语步句式|theorem|句式功能为“[X]和[Y]均有界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0058|若满足假设[X]，则[Y]成立。|If Assumption [X] is satisfied, [Y] holds.||["假设[X]成立时，[Y]成立。", "在假设[X]下，[Y]成立。"]|["Under Assumption [X], [Y] holds.", "Assumption [X] implies [Y]."]|global|语步句式|theorem|句式功能为“若满足假设[X]，则[Y]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0059|下述定理给出[X]的充分条件。|The following theorem gives sufficient conditions for [X].||["以下定理给出保证[X]成立的条件。", "由下述定理可得[X]的充分条件。"]|["The next theorem provides conditions ensuring [X].", "Sufficient conditions for [X] are given in the following theorem."]|global|语步句式|theorem|句式功能为“下述定理给出[X]的充分条件”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0060|下述引理给出[X]的界。|The following lemma gives a bound on [X].||["以下引理对[X]给出估计界。", "[X]的界由下述引理给出。"]|["The next lemma bounds [X].", "A bound on [X] is given in the following lemma."]|global|语步句式|theorem|句式功能为“下述引理给出[X]的界”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0061|由[X]可得[Y]。|From [X] we obtain [Y].||["根据[X]得到[Y]。", "由[X]推出[Y]。"]|["It follows from [X] that [Y] holds.", "[X] yields [Y]."]|global|语步句式|proof|句式功能为“由[X]可得[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0062|对[X]取期望可得[Y]。|Taking expectations on both sides of [X] yields [Y].||["对[X]两端取期望，得到[Y]。", "由[X]两边的期望可得[Y]。"]|["We obtain [Y] by taking expectations in [X].", "Taking expectations in [X] gives [Y]."]|global|语步句式|proof|句式功能为“对[X]取期望可得[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0063|这表明[X]成立。|This implies that [X] holds.||["由此推出[X]。", "因此[X]成立。"]|["It follows that [X] holds.", "Hence [X] holds."]|global|语步句式|proof|句式功能为“这表明[X]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0064|结合[X]与[Y]，可得[Z]。|Combining [X] and [Y], we conclude that [Z] holds.||["由[X]和[Y]共同推出[Z]。", "联立[X]与[Y]得到[Z]。"]|["Together, [X] and [Y] imply [Z].", "We deduce [Z] from [X] and [Y]."]|global|语步句式|proof|句式功能为“结合[X]与[Y]，可得[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0065|[X]的证明分为两步。|The proof of [X] proceeds in two steps.||["分两步证明[X]。", "下面分两个步骤证明[X]。"]|["We prove [X] in two steps.", "We divide the proof of [X] into two steps."]|global|语步句式|proof|句式功能为“[X]的证明分为两步”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0066|为证明[X]，只需证明[Y]。|To prove that [X] holds, it suffices to show [Y].||["证明[Y]即可得到[X]。", "要证[X]，证[Y]即可。"]|["It suffices to establish [Y] to prove [X].", "A proof of [Y] establishes [X]."]|global|语步句式|proof|句式功能为“为证明[X]，只需证明[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0067|由引理[X]可推出[Y]。|We can derive [Y] from Lemma [X].||["应用引理[X]得[Y]。", "根据引理[X]可得[Y]。"]|["Lemma [X] yields [Y].", "Applying Lemma [X] gives [Y]."]|global|语步句式|proof|句式功能为“由引理[X]可推出[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0068|将[Y]代入[Z]得到[X]。|[X] is obtained by substituting [Y] into [Z].||["把[Y]代入[Z]可得[X]。", "[X]由[Y]代入[Z]而得。"]|["Substituting [Y] into [Z] gives [X].", "We obtain [X] upon substitution of [Y] into [Z]."]|global|语步句式|proof|句式功能为“将[Y]代入[Z]得到[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0069|此时[X]成立。|In this case, [X] holds.||["在该情形下有[X]。", "对这种情形，[X]成立。"]|["[X] holds in this case.", "For this case, we have [X]."]|global|语步句式|proof|句式功能为“此时[X]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0070|应用[X]可得[Y]。|[Y] can be obtained by applying [X].||["利用[X]得到[Y]。", "由[X]的应用可得[Y]。"]|["Applying [X] yields [Y].", "An application of [X] gives [Y]."]|global|语步句式|proof|句式功能为“应用[X]可得[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0071|先证[X]成立。|We first prove that [X] holds.||["首先证明[X]。", "第一步证明[X]成立。"]|["We begin by proving [X].", "The first step is to establish [X]."]|global|语步句式|proof|句式功能为“先证[X]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0072|至此，[X]得证。|This completes the proof of [X].||["[X]的证明完毕。", "这就证明了[X]。"]|["The proof of [X] is complete.", "This proves [X]."]|global|语步句式|proof|句式功能为“至此，[X]得证”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0073|用归纳法证明[X]。|We prove [X] by induction.||["对[X]采用归纳法证明。", "下文归纳证明[X]。"]|["The proof of [X] is by induction.", "We use induction to establish [X]."]|global|语步句式|proof|句式功能为“用归纳法证明[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0074|由不等式[X]可得[Y]。|It follows from inequality [X] that [Y] holds.||["根据不等式[X]，[Y]成立。", "不等式[X]蕴含[Y]。"]|["Inequality [X] implies [Y].", "By inequality [X], we obtain [Y]."]|global|语步句式|proof|句式功能为“由不等式[X]可得[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0075|不失一般性，设[X]。|Without loss of generality, assume [X].||["可不失一般性地假设[X]。", "不妨设[X]。"]|["We may assume [X] without loss of generality.", "There is no loss of generality in assuming [X]."]|global|语步句式|proof|句式功能为“不失一般性，设[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0076|将[X]与[Y]进行比较。|We compare [X] with [Y].||["比较[X]和[Y]。", "以[Y]为基准考察[X]。"]|["We evaluate [X] against [Y].", "[X] is compared with [Y]."]|global|语步句式|simulation|句式功能为“将[X]与[Y]进行比较”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0077|如图[X]所示，[Y]。|As shown in Fig. [X], [Y].||["由图[X]可见，[Y]。", "图[X]显示，[Y]。"]|["Figure [X] shows that [Y].", "As Fig. [X] illustrates, [Y]."]|global|语步句式|simulation|句式功能为“如图[X]所示，[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|图号后给出可观察趋势，并注明比较区间。|
|PHR-0078|[X]和[Y]见图[Z]。|[X] and [Y] are shown in Fig. [Z].||["图[Z]给出了[X]和[Y]。", "[X]与[Y]如图[Z]所示。"]|["Figure [Z] displays [X] and [Y].", "Figure [Z] presents [X] and [Y]."]|global|语步句式|simulation|句式功能为“[X]和[Y]见图[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|复数主语指多组结果，单一曲线用 is shown。|
|PHR-0079|进行了[X]次蒙特卡洛仿真。|We run [X] Monte Carlo simulations.||["共开展[X]次蒙特卡洛试验。", "蒙特卡洛仿真次数为[X]。"]|["We perform [X] Monte Carlo trials.", "The experiment comprises [X] Monte Carlo runs."]|global|语步句式|simulation|句式功能为“进行了[X]次蒙特卡洛仿真”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0080|通过数值仿真考察[X]。|We examine [X] through numerical simulations.||["采用数值仿真分析[X]。", "数值仿真用于评估[X]。"]|["Numerical simulations are used to assess [X].", "We simulate the system to evaluate [X]."]|global|语步句式|simulation|句式功能为“通过数值仿真考察[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0081|与[X]相比，[Y]降低了[Z]。|Compared with [X], [Y] decreases by [Z].||["相对于[X]，[Y]的降幅为[Z]。", "以[X]为基准，[Y]减少了[Z]。"]|["Relative to [X], [Y] falls by [Z].", "The reduction in [Y] relative to [X] is [Z]."]|global|语步句式|simulation|句式功能为“与[X]相比，[Y]降低了[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0082|在指标[Z]上比较[X]和[Y]。|We compare [X] and [Y] in terms of [Z].||["以[Z]为指标对比[X]与[Y]。", "选取[Z]评价[X]与[Y]的相对表现。"]|["We use [Z] to compare [X] with [Y].", "Our comparison of [X] and [Y] is based on [Z]."]|global|语步句式|simulation|句式功能为“在指标[Z]上比较[X]和[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0083|考察[X]对[Y]的影响。|We assess the impact of [X] on [Y].||["分析[X]如何影响[Y]。", "评估[X]对[Y]的作用。"]|["We study how [X] affects [Y].", "We evaluate the effect of [X] on [Y]."]|global|语步句式|simulation|句式功能为“考察[X]对[Y]的影响”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0084|以算例[X]说明[Y]。|We use Example [X] to illustrate [Y].||["通过算例[X]展示[Y]。", "算例[X]用于说明[Y]。"]|["Example [X] illustrates [Y].", "We illustrate [Y] with Example [X]."]|global|语步句式|simulation|句式功能为“以算例[X]说明[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0085|将[X]设为[Y]。|[X] is set to [Y].||["[X]取值为[Y]。", "取[X]为[Y]。"]|["We set [X] to [Y].", "We choose [Y] for [X]."]|global|语步句式|simulation|句式功能为“将[X]设为[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0086|初始状态取[X]。|The initial state is [X].||["设系统初始状态为[X]。", "系统从状态[X]出发。"]|["We initialize the system at [X].", "The system starts from state [X]."]|global|语步句式|simulation|句式功能为“初始状态取[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0087|算例[X]考察[Y]。|Simulation example [X] examines [Y].||["在仿真算例[X]中分析[Y]。", "通过算例[X]研究[Y]。"]|["We study [Y] in simulation example [X].", "We use simulation example [X] to investigate [Y]."]|global|语步句式|simulation|句式功能为“算例[X]考察[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0088|表[X]列出[Y]。|Table [X] lists [Y].||["[Y]见表[X]。", "表[X]汇总了[Y]。"]|["[Y] is reported in Table [X].", "Table [X] summarizes [Y]."]|global|语步句式|simulation|句式功能为“表[X]列出[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0089|以[X]评估所提方法的性能。|We use [X] to assess the performance of the proposed method.||["采用指标[X]评价所提方法。", "所提方法的性能用[X]衡量。"]|["We evaluate the proposed method using [X].", "We measure the performance of the proposed method by [X]."]|global|语步句式|simulation|句式功能为“以[X]评估所提方法的性能”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0090|在无[X]的情况下测定[Y]。|We measure [Y] in the absence of [X].||["无[X]时，测量[Y]。", "不引入[X]，测定[Y]。"]|["We measure [Y] without [X].", "In the absence of [X], we measure [Y]."]|global|语步句式|simulation|句式功能为“在无[X]的情况下测定[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0091|[X]的改善以[Y]为代价。|[X] improves at the cost of [Y].||["改善[X]需付出[Y]的代价。", "以[Y]为代价改善了[X]。"]|["The improvement in [X] comes at the expense of [Y].", "The gain in [X] comes at a cost of [Y]."]|global|语步句式|discussion|句式功能为“[X]的改善以[Y]为代价”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0092|后续将研究[X]。|In future work, we will address [X].||["下一步将考察[X]。", "[X]留待后续研究。"]|["We leave [X] for future research.", "We plan to investigate [X]."]|global|语步句式|discussion|句式功能为“后续将研究[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0093|[X]有所改善，但[Y]下降。|[X] improves, whereas [Y] declines.||["尽管[X]改善，[Y]却下降。", "[Y]下降的同时，[X]有所改善。"]|["Although [X] improves, [Y] decreases.", "[X] improves, but [Y] falls."]|global|语步句式|discussion|句式功能为“[X]有所改善，但[Y]下降”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0094|相比之下，[X]保持不变。|In contrast, [X] remains unchanged.||["与此不同，[X]未发生变化。", "相较而言，[X]没有变化。"]|["By contrast, [X] does not change.", "[X], in contrast, stays constant."]|global|语步句式|discussion|句式功能为“相比之下，[X]保持不变”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0095|[X]的计算复杂度为[Y]。|The computational complexity of [X] is [Y].||["[X]所需计算的复杂度为[Y]。", "对[X]而言，计算复杂度为[Y]。"]|["[X] has computational complexity [Y].", "The complexity of computing [X] is [Y]."]|global|语步句式|discussion|句式功能为“[X]的计算复杂度为[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0096|特别地，当[X]成立时，[Y]成立。|In particular, [Y] holds when [X] holds.||["对于[X]这一特例，[Y]成立。", "在[X]这一特殊情形下，[Y]成立。"]|["In the special case of [X], [Y] holds.", "For the particular case [X], we have [Y]."]|global|语步句式|discussion|句式功能为“特别地，当[X]成立时，[Y]成立”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0097|因此，[X]减小。|As a result, [X] decreases.||["由此导致[X]下降。", "其结果是[X]降低。"]|["Consequently, [X] falls.", "This leads to a reduction in [X]."]|global|语步句式|discussion|句式功能为“因此，[X]减小”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0098|[X]对[Y]的影响取决于[Z]。|The effect of [X] on [Y] depends on [Z].||["[Z]决定[X]对[Y]的作用。", "[X]如何影响[Y]取决于[Z]。"]|["How [X] affects [Y] depends on [Z].", "[Z] determines the influence of [X] on [Y]."]|global|语步句式|discussion|句式功能为“[X]对[Y]的影响取决于[Z]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0099|[X]和[Y]之间存在权衡。|There is a trade-off between [X] and [Y].||["需在[X]与[Y]之间作出权衡。", "[X]与[Y]之间存在折中关系。"]|["[X] must be balanced against [Y].", "A trade-off arises between [X] and [Y]."]|global|语步句式|discussion|句式功能为“[X]和[Y]之间存在权衡”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0100|实际应用中需考虑[X]。|In practical applications, [X] must be considered.||["实际应用需计及[X]。", "应用时应考虑[X]。"]|["Practical applications require consideration of [X].", "[X] must be taken into account in practice."]|global|语步句式|discussion|句式功能为“实际应用中需考虑[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0101|与[X]相比，[Y]所需的[Z]较少。|In comparison with [X], [Y] requires less [Z].||["[Y]所需的[Z]少于[X]。", "相较于[X]，[Y]对[Z]的需求较低。"]|["[Y] requires less [Z] than [X].", "Compared with [X], [Y] needs less [Z]."]|global|语步句式|discussion|句式功能为“与[X]相比，[Y]所需的[Z]较少”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0102|[X]仍受[Y]限制。|[X] remains limited by [Y].||["[Y]仍限制着[X]。", "[X]仍存在[Y]这一局限。"]|["[Y] still limits [X].", "[X] continues to suffer from [Y]."]|global|语步句式|discussion|句式功能为“[X]仍受[Y]限制”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0103|该方法可推广到[X]。|The method can be extended to [X].||["该方法也适用于[X]这一扩展情形。", "可将该方法扩展至[X]。"]|["The approach admits an extension to [X].", "We can extend the method to [X]."]|global|语步句式|discussion|句式功能为“该方法可推广到[X]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0104|[X]仍是一个待解决的问题。|[X] remains an open problem.||["[X]尚未解决。", "[X]仍有待研究。"]|["[X] is still unresolved.", "[X] remains to be addressed."]|global|语步句式|discussion|句式功能为“[X]仍是一个待解决的问题”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|
|PHR-0105|[X]取决于[Y]。|[X] depends on [Y].||["[Y]影响[X]的取值。", "[X]随[Y]而变。"]|["The value of [X] depends on [Y].", "[X] varies with [Y]."]|global|语步句式|discussion|句式功能为“[X]取决于[Y]”。槽位依原文补足，保留成立条件和证据强度。|approved|T1_TopJournal|同篇论文全文统一。按原文保留对象、假设与量词。|

## 反直译与禁词规则

|规则编号|lang|匹配表达式|风险示例|建议改法|category|适用范围|evidence_tier|原因|
|---|---|---|---|---|---|---|---|---|
|RULE-0047|en|observation lag|observation lag|measurement delay|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0048|en|(?i)\bsynchronous correlated\b|synchronous correlated|synchronously correlated|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0049|en|random event-triggered mechanism|random event-triggered mechanism|stochastic event-triggered mechanism|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0050|en|communication ratio|communication ratio|communication rate|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0051|en|fake data injection|fake data injection|false data injection|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0052|en|volume kalman|volume kalman|cubature Kalman|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0053|en|traceless kalman|traceless kalman|unscented Kalman|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0054|en|(?i)(?<!sensor )(?<!within the )(?<!whole )\bnetwork system\b|network system|networked system|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0055|en|(?i)(?<!issue of )(?<!enhance the )\bprivacy protection of\b|privacy protection of|privacy preservation|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0056|en|half homomorphic|half homomorphic|partially homomorphic encryption|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0057|en|(?i)\bsecret key (?:for\|of) (?:the )?paillier\b|secret key for paillier|Paillier private key|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0058|en|mean convergence|mean convergence|convergence in the mean|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0059|en|trigger gap|trigger gap|inter-event interval|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0060|en|weak measurement|weak measurement|fading measurement|calque|global|T4_Candidate|v2 风险提示，按定义复核。替换为迁移建议，禁止自动替换。|
|RULE-0061|en|(?i)\baiming\s+at\s+the\s+problem\s+of\b|aiming at the problem of|We address|calque|global|T4_Candidate|句首先点明研究对象。 仅提示，按上下文复核。|
|RULE-0062|en|(?i)\bin\s+this\s+paper,\s+we\s+mainly\s+study\b|in this paper, we mainly study|We study|calque|global|T4_Candidate|没有主次对照时删去空泛限定。 仅提示，按上下文复核。|
|RULE-0063|en|(?i)\bobey\s+a\s+Gaussian\s+distribution\b|obey a Gaussian distribution|follow a Gaussian distribution|calque|global|T4_Candidate|随机变量可直接写成高斯变量。 仅提示，按上下文复核。|
|RULE-0064|en|(?i)\bin\s+mean\s+square\s+meaning\b|in mean square meaning|in the mean-square sense|calque|global|T4_Candidate|注明均方意义及具体性质。 仅提示，按上下文复核。|
|RULE-0065|en|(?i)\baccording\s+to\s+the\s+simulation\s+results\s+we\s+can\s+know\b|according to the simulation results we can know|The simulations indicate|calque|global|T4_Candidate|直接陈述数值观察。 仅提示，按上下文复核。|
|RULE-0066|en|(?i)\bmake\s+a\s+research\s+on\b|make a research on|investigate|calque|global|T4_Candidate|用研究动作作谓语。 仅提示，按上下文复核。|
|RULE-0067|en|(?i)\bdo\s+a\s+simulation\s+experiment\s+to\s+verify\b|do a simulation experiment to verify|simulate the system to assess|calque|global|T4_Candidate|仿真只支持给定设置。 仅提示，按上下文复核。|
|RULE-0068|en|(?i)\bcan\s+well\s+solve\s+the\s+problem\s+of\b|can well solve the problem of|addresses|calque|global|T4_Candidate|保留具体指标，删除无依据的程度词。 仅提示，按上下文复核。|
|RULE-0069|en|(?i)\bunder\s+the\s+premise\s+that\b|under the premise that|provided that|calque|global|T4_Candidate|引入充分条件时可简化。 仅提示，按上下文复核。|
|RULE-0070|en|(?i)\bthe\s+proposed\s+algorithm\s+in\s+this\s+paper\b|the proposed algorithm in this paper|the proposed algorithm|calque|global|T4_Candidate|去除重复指代。 仅提示，按上下文复核。|
|RULE-0071|en|(?i)\bwe\s+can\s+get\s+the\s+following\s+conclusion\s+that\b|we can get the following conclusion that|we conclude that|calque|global|T4_Candidate|推论需注明依据。 仅提示，按上下文复核。|
|RULE-0072|en|(?i)\bthe\s+simulation\s+results\s+prove\s+that\b|the simulation results prove that|the simulation results indicate that|calque|global|T4_Candidate|数值现象不构成一般证明。 仅提示，按上下文复核。|
|RULE-0073|en|(?i)\bthe\s+error\s+is\s+convergence\b|the error is convergence|the error converges|calque|global|T4_Candidate|仅在有收敛依据时使用。 仅提示，按上下文复核。|
|RULE-0074|en|(?i)\bthe\s+covariance\s+is\s+positive\s+defined\b|the covariance is positive defined|the covariance is positive definite|calque|global|T4_Candidate|先核对正定与半正定。 仅提示，按上下文复核。|
|RULE-0075|en|(?i)\bit\s+is\s+worth\s+noting\s+that\b(?=[^。\n]{0,450}\bit\s+is\s+worth\s+noting\s+that\b)|it is worth noting that ... it is worth noting that|state the observation directly|ai_cliche|global|T4_Candidate|同一段落重复时精简，保留必要例外。 仅提示，按上下文复核。|
|RULE-0076|en|(?i)\bdramatically\s+improves\s+performance\b(?![^.!?\n]{0,70}\d)|dramatically improves performance|report the metric and change|ai_cliche|global|T4_Candidate|检查相邻数值和基准。 仅提示，按上下文复核。|
|RULE-0077|en|(?i)\bremarkably\s+improves\s+performance\b(?![^.!?\n]{0,70}\d)|remarkably improves performance|specify the observed gain|ai_cliche|global|T4_Candidate|缺少比较量时删除程度副词。 仅提示，按上下文复核。|
|RULE-0078|en|(?i)\bsignificantly\s+improves\s+performance\b(?![^.!?\n]{0,70}\d)|significantly improves performance|report the effect size|ai_cliche|global|T4_Candidate|区分统计显著性和数值差异。 仅提示，按上下文复核。|
|RULE-0079|zh|值得注意的是(?=[^。\n]{0,450}值得注意的是)|值得注意的是 ... 值得注意的是|直接说明例外条件|ai_cliche|global|T4_Candidate|只提示近距离重复。 仅提示，按上下文复核。|
|RULE-0080|zh|众所周知|众所周知|给出依据或引文|ai_cliche|global|T4_Candidate|避免以共识代替论据。 仅提示，按上下文复核。|
|RULE-0081|zh|总而言之|总而言之|概括具体结果|ai_cliche|global|T4_Candidate|若已有小结可删除。 仅提示，按上下文复核。|
|RULE-0082|zh|具有十分重要的理论意义和实际应用价值|具有十分重要的理论意义和实际应用价值|说明解决的具体问题|ai_cliche|global|T4_Candidate|避免无证据的评价。 仅提示，按上下文复核。|
|RULE-0083|zh|(?<!图中)(?<!\) )(?<!）)不难看出|不难看出|给出推导依据|ai_cliche|global|T4_Candidate|关键步骤应明确所用关系。 仅提示，按上下文复核。|
|RULE-0084|zh|毋庸置疑|毋庸置疑|列明条件|ai_cliche|global|T4_Candidate|语气不能替代理由。 仅提示，按上下文复核。|
|RULE-0085|en|(?i)\buniformly\s+bounded\s+and\s+hence\s+asymptotically\s+stable\b|uniformly bounded and hence asymptotically stable|uniformly bounded|math_boundary|global|T4_Candidate|仅有一致有界不能推出渐近稳定。 仅提示，按上下文复核。|
|RULE-0086|zh|一致有界因而渐近稳定|一致有界因而渐近稳定|一致有界|math_boundary|global|T4_Candidate|渐近稳定需要独立论证。 仅提示，按上下文复核。|
|RULE-0087|zh|未触发即丢包|未触发即丢包|未触发时不发送|math_boundary|global|T4_Candidate|丢包以已发送为前提。 仅提示，按上下文复核。|
|RULE-0088|zh|不相关即相互独立|不相关即相互独立|不相关|math_boundary|global|T4_Candidate|核实联合高斯等附加条件。 仅提示，按上下文复核。|
|RULE-0089|zh|可检测性等同于可观测性|可检测性等同于可观测性|按原假设分别表述|math_boundary|global|T4_Candidate|两种性质一般不等价。 仅提示，按上下文复核。|
|RULE-0090|zh|均方有界即几乎必然有界|均方有界即几乎必然有界|均方有界|math_boundary|global|T4_Candidate|不能直接推出样本路径有界。 仅提示，按上下文复核。|

## 重点易混辨析

|辨析编号|concept_ids|术语组|推荐区分|适用范围|
|---|---|---|---|---|
|DIS-0001|["TERM-0104", "TERM-0105"]|privacy preservation / privacy protection / privacy-preserving|方法名用 privacy-preserving；名词目标优先 privacy preservation；privacy protection 可用于一般表述。|global|
|DIS-0002|["TERM-0092", "TERM-0093"]|stealthy attack / covert attack|stealthy 泛指规避检测；covert 在 CPS 控制理论中常指利用系统动态或零动态形成的隐蔽攻击。|global|
|DIS-0003|["TERM-0065", "TERM-0067"]|packet dropout / packet loss / missing measurement|dropout/loss 指网络丢包；missing measurement 指量测缺失，原因可包括丢包、传感器失效、调度和未采样。|global|
|DIS-0004|["TERM-0063", "TERM-0068"]|measurement delay / observation lag|measurement delay 指量测延迟到达；lag 常指动态滞后。|global|
|DIS-0005|["TERM-0077", "TERM-0078", "TERM-0079", "TERM-0080"]|correlated / cross-correlated / autocorrelated / synchronously correlated|分别为相关、互相关、自相关和同期相关；synchronously correlated 指同一时刻相关，不是时钟同步。|global|
|DIS-0006|["TERM-0021", "TERM-0022", "TERM-0024"]|CI / SCI / matrix-weighted fusion|CI 面向未知互协方差的一致性融合；SCI 是序贯实现；矩阵加权通常需要已知/估计互协方差。|global|
|DIS-0007|["TERM-0033", "TERM-0034", "TERM-0035"]|UKF / CKF / UIF|UKF 为无迹卡尔曼；CKF 为容积卡尔曼；UIF 为无迹信息滤波。|global|
|DIS-0008|["TERM-0122", "TERM-0127", "TERM-0130"]|differential privacy noise / random offset / artificial noise|DP 噪声有隐私预算和机制；随机偏移是掩码/编码平移；人工噪声用于降低窃听推断质量。|global|
|DIS-0009|["TERM-0109", "TERM-0111", "TERM-0113"]|partially / semi / somewhat homomorphic encryption|PHE 指仅支持一种有限同态运算；semi-HE 可见于控制论文但含义不稳定；SHE 指有限深度同态。|global|
|DIS-0010|["TERM-0134", "TERM-0135", "TERM-0149", "TERM-0269", "TERM-0268"]|consensus / consistency|consensus 指节点趋同，一致估计按02.0466指统计极限。另需区分滤波估计一致性，CI 按原文检验矩阵覆盖，三者分别建档。|global|
|DIS-0011|["TERM-0144", "TERM-0141"]|accuracy / precision|accuracy 为准确度，precision 为精密度。|global|
|DIS-0012|["TERM-0053", "TERM-0054"]|communication rate / transmission rate|communication rate 在本库是通信次数占比；transmission rate 可指比特率、传输成功率或发送速率。|global|
|DIS-0013|["TERM-0011", "TERM-0202", "TERM-0204"]|状态估计 状态估计值 状态估计器|分别指过程、结果和映射。|global|
|DIS-0014|["TERM-0194", "TERM-0247", "TERM-0040", "TERM-0140", "TERM-0141"]|估计误差 预测误差 估计误差协方差 均方误差 均方根误差|区分信息集、中心化二阶矩、平方范数期望及其平方根。|global|
|DIS-0015|["TERM-0265", "TERM-0166"]|一致可观测性 集体一致均匀可观性|前者强调对起始时刻一致，后者还需明确联合量测集合。|global|
|DIS-0016|["TERM-0197", "TERM-0203", "TERM-0147", "TERM-0148"]|上界 下界 一致有界 收敛性|界的存在不能推出极限存在。|global|
|DIS-0017|["TERM-0221", "TERM-0188", "TERM-0163"]|量化 量化误差 量化通信|区分映射、误差与通信机制。|global|
|DIS-0018|["TERM-0187"]|模数与模运算|模数 modulus 是取模所用的数，模运算 modular arithmetic 涉及运算，取模操作可写 modulo operation。|global|

