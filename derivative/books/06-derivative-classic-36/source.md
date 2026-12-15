## 少 刷 三 十 六 题 导 数 经 典

## 导数经典 36 题

【题型一：不等式恒成立-单变量】

【第01题】

(2017•广东模拟) 已知 $f(x)=\ln x+\frac{a}{x}$ .

（1）求 $f(x)$ 的单调区间和极值；

（2）若对任意 x > 0，均有 $x(2\ln a - \ln x) \leq a$ 恒成立，求正数 a 的取值范围.

【分析】（1）求出函数的导数，通过讨论 $a$ 的范围求出函数的单调区间，从而求出函数的极值即可；

（2）问题转化为 $2 \ln a \leq \ln a + 1$ ，求出 a 的范围即可.

【解答】解：（1） $f(x)=\ln x+\frac{a}{x}$ （x>0），

$$
f ^ {\prime} (x) = \frac {1}{x} - \frac {a}{x ^ {2}} = \frac {x - a}{x ^ {2}} (x > 0),
$$

当 $a \leq 0$ 时， $f'(x) > 0$ ， $f(x)$ 在 $(0, +\infty)$ 上递增，无极值；

当 a>0 时，0<x<a 时， $f'(x)<0$ ， $f(x)$ 在 $(0,a)$ 上递减，x>a 时， $f'(x)>0$ ， $f(x)$ 在 $(a,+\infty)$ 上递增，

$f(x)_{\text{极小值}} = f(a) = \ln a + 1$ ，无极大值.

（2）若对任意 $x > 0$ ，均有 $x(2\ln a - \ln x) \leq a$ 恒成立，

即对任意 $x > 0$ ，均有 $2\ln a \leq \ln x + \frac{a}{x}$ 恒成立，

由（1）得：a>0 时， $f(x)$ 的最小值是 $\ln a+1$ ，

故问题转化为： $2\ln a \leq \ln a + 1$ ，即 $\ln a \leq 1$ ，

故 $0 < a \leq \mathrm{e}$ .

【点评】本题考查了函数的单调性、极值问题，考查导数的应用以及分类讨论思想，考查转化思想，是一道中档题.

【第02题】

(2019·西安一模) 已知函数 $f(x)=(x-1)e^{x}-ax^{2}$ （其中 e 为自然对数的底数）.

（1）判断函数 $f(x)$ 极值点的个数，并说明理由；

（2）若对任意的 x > 0， $f(x) + e^{x} \geq x^{3} + x$ ，求 a 的取值范围.

【分析】（1）首先求得导函数，然后分类讨论确定函数的极值点的个数即可；

（2）将原问题转化为恒成立的问题，然后分类讨论确定实数 $a$ 的取值范围即可.

【解答】解：（1）∵ $f'(x)=xe^{x}-2ax=x(e^{x}-2a)$ ,

当 $a \leq 0$ 时， $f(x)$ 在 $(-\infty, 0)$ 上单调递减，在 $(0, +\infty)$ 上单调递增， $f(x)$ 有 1 个极值点；

当 $0 < a < \frac{1}{2}$ 时， $f(x)$ 在 $(- \infty, \ln 2a)$ 上单调递增，在 $(\ln 2a, 0)$ 上单调递减，在 $(0, +\infty)$ 上单调

递增， $f(a)$ 有 2 个极值点；

当 $a = \frac{1}{2}$ 时， $f(x)$ 在 $\mathbf{R}$ 上单调递增，此时函数没有极值点；

当 $a > \frac{1}{2}$ 时， $f(x)$ 在 $(- \infty, 0)$ 上单调递增，在 $(0, \ln 2a)$ 上单调递减，在 $(\ln 2a, +\infty)$ 上单调递增， $f(a)$ 有2个极值点.

综上，当 $a = \frac{1}{2}$ 时， $f(x)$ 没有极值点；当 $a \leq 0$ 时， $f(x)$ 有1个极值点；当 $a > 0$ 且 $a \neq \frac{1}{2}$ 时， $f(x)$ 有2个极值点.

(2) 由 $f(x) + \mathrm{e}^x \geq x^3 + x$ 得 $x\mathrm{e}^x - x^3 - ax^2 - x \geq 0$ .

当 x>0 时， $e^{x}-x^{2}-ax-1\geq0$ ，

即 $a \leq \frac{\mathrm{e}^x - x^2 - 1}{x}$ 对 $\forall x > 0$ 恒成立.

设 $g(x) = \frac{\mathrm{e}^x - x^2 - 1}{x}$ （ $x > 0$ ），

$$
g ^ {\prime} (x) = \frac {(x - 1) (\mathrm{e} ^ {x} - x - 1)}{x ^ {2}}
$$

设 $h(x)=\mathrm{e}^{x}-x-1$ ，则 $h'(x)=\mathrm{e}^{x}-1$ ，

由 x>0 可知 $h'(x)>0$ ， $h(x)$ 在 $(0,+\infty)$ 上单调递增，

$h(x)>h(0)=0$ ，即 $e^{x}>x+1$ ，

∴ $g(x)$ 在 $(0,1)$ 上单调递减，在 $(1,+\infty)$ 上单调递增，

$$
\therefore g (x) \geq g (1) = e - 2,
$$

$\therefore a \leq e - 2$ 

故 a 的取值范围是 $(-∞, e-2]$ .

【点评】本题主要考查导数研究函数的极值点，导数研究不等式恒成立的方法，分类讨论的数学思想等知识，属于中等题.

【第03题】

（2017 春·太仆寺旗校级期末）已知函数 $f(x)=x-a\ln x$ ， $g(x)=-\frac{1+a}{x}$ （ $a\in R$ ）.

（1）若 $a = 1$ ，求函数 $f(x)$ 的极小值；

（2）设函数 $h(x) = f(x) - g(x)$ ，求函数 $h(x)$ 的单调区间；

（3）若在区间 $[1, e]$ 上存在一点 $x_0$ ，使得 $f(x_0) < g(x_0)$ 成立，求 $a$ 的取值范围.

【分析】（1）先求出其导函数，让其大于0求出增区间，小于0求出减区间即可得到函数的单调区间进而求出函数 $f(x)$ 的极值；

（2）先求出函数 $h(x)$ 的导函数，分情况讨论让其大于0求出增区间，小于0求出减区间即可得到函数的单调区间；

（3）先把 $f(x_{0}) < g(x_{0})$ 成立转化为 $h(x_{0}) < 0$ ，即函数 $h(x) = x + \frac{1 + a}{x} - a \ln x$ 在 $[1, e]$ 上的最小值小于零；再结合（2）的结论分情况讨论求出其最小值即可求出 a 的取值范围.

【解答】解：（1） $f(x)$ 的定义域为 $(0, +\infty)$ ,

当 a=1 时， $f(x)=x-\ln x$ ， $f'(x)=1-\frac{1}{x}=\frac{x-1}{x}$ ，

<table><tr><td>x</td><td>(0,1)</td><td>1</td><td>(1,+∞)</td></tr><tr><td>f&#x27;(x)</td><td>-</td><td>0</td><td>+</td></tr><tr><td>f(x)</td><td>减</td><td>极小</td><td>增</td></tr></table>

所以 $f(x)$ 在 $x = 1$ 处取得极小值1.

(2) $h(x) = x + \frac{1 + a}{x} - a\ln x$ 

$$
h ^ {\prime} (x) = 1 - \frac {1 + a}{x ^ {2}} - \frac {a}{x} = \frac {(x + 1) [ x - (1 + a) ]}{x ^ {2}},
$$

①当 $a+1>0$ 时，即 a>-1 时，在 $(0,1+a)$ 上 $h'(x)<0$ ，在 $(1+a,+\infty)$ 上 $h'(x)>0$ ，

所以 $h(x)$ 在 $(0,1 + a)$ 上单调递减，在 $(1 + a, + \infty)$ 上单调递增；

②当 $1+a\leq0$ ，即 $a\leq-1$ 时，在 $(0,+\infty)$ 上 $h'(x)>0$ ，

所以，函数 $h(x)$ 在 $(0, +\infty)$ 上单调递增.

（3）在区间 $[1, e]$ 上存在一点 $x_0$ ，使得 $f(x_0) < g(x_0)$ 成立，即在 $[1, e]$ 上存在一点 $x_0$ ，使得 $h(x_0) < 0$ ，

即函数 $h(x) = x + \frac{1 + a}{x} - a\ln x$ 在 $[1, e]$ 上的最小值小于零.

由（2）可知，

①当 $1+a\geq e$ ，即 $a\geq e-1$ 时， $h(x)$ 在 $[1,e]$ 上单调递减，

所以 $h(x)$ 的最小值为 $h(e)$ ,

由 $h(e)=e+\frac{1+a}{e}-a<0$ 可得 $a>\frac{e^{2}+1}{e-1}$ ,

因为 $\frac{e^{2}+1}{e-1}>e-1$ ，

所以 $a > \frac{e^{2} + 1}{e - 1}$ ;

②当 $1+a\leq1$ ，即 $a\leq0$ 时， $h(x)$ 在 $[1,e]$ 上单调递增，

所以 $h(x)$ 最小值为 $h(1)$ ，由 $h(1)=1+1+a<0$ 可得 a<-2；

③当 $1<1+a<e$ ，即0<a<e-1时，可得 $h(x)$ 最小值为 $h(1+a)$ ，

因为 $0 < \ln(1 + a) < 1$ ，

所以， $0 < a \ln(1 + a) < a$ ，

故 $h(1 + a) = 2 + a - a\ln (1 + a) > 2$ 

此时， $h(1 + a) < 0$ 不成立.

综上可得，所求 $a$ 的范围是： $a > \frac{\mathrm{e}^2 + 1}{\mathrm{e} - 1}$ 或 $a < -2$ ：

【点评】本题第一问考查利用导函数来研究函数的极值．在利用导函数来研究函数的极值时，分三步①求导函数，②求导函数为0的根，③判断根左右两侧的符号，若左正右负，原函数取极大值；若左负右正，原函数取极小值.

【第04题】

(2019•蚌埠一模) 已知函数 $f(x)=a(x^{2}-x)-\ln x$ .

（1）当 $a = 1$ 时，求函数 $f(x)$ 的单调区间；

(2) 若 $f(x) \geq 0$ 恒成立，求 a 的值.

【分析】（1）代入 $a$ 的值，求出函数的导数，解关于导函数的不等式，求出函数的单调区间即可；

（2）通过讨论 $x$ 的范围，问题转化为 $0 < x < 1$ 时， $a \leq \frac{\ln x}{x^2 - x}$ ， $x > 1$ 时， $a \geq \frac{\ln x}{x^2 - x}$ ，令 $g(x) = \frac{\ln x}{x^2 - x}$ ，根据函数的最值求出 $a$ 的范围，取交集即可.

【解答】解：（1）a=1 时， $f(x)=x^{2}-x-\ln x$ ， $(x>0)$ 

故 $f'(x)=2x-1-\frac{1}{x}=\frac{(2x+1)(x-1)}{x}$ ,

令 $f'(x)>0$ ，解得：x>1，

令 $f'(x)<0$ ，解得：0<x<1，

故 $f(x)$ 在 $(0,1)$ 递减，在 $(1,+\infty)$ 递增.

(2) 若 $f(x) \geq 0$ 恒成立，即 $a(x^{2} - x) \geq \ln x$ ,

① $x\in(0,1)$ 时， $x^{2}-x<0$ ，问题转化为 $a\leq\frac{\ln x}{x^{2}-x}$ （ $x\in(0,1)$ ），x>1时， $x^{2}-x>0$ ，问题转化为 $a\geq\frac{\ln x}{x^{2}-x}$ （x>1），

令 $g(x) = \frac{\ln x}{x^2 - x}$ 

则 $g'(x)=\frac{x-1-(2x-1)\ln x}{(x^{2}-x)^{2}}$ ,

令 $h(x)=x-1-(2x-1)\ln x$ ,

则 $h'(x) = -1 + \frac{1}{x} - 2 \ln x, \quad h''(x) = -\frac{1}{x^{2}} - \frac{2}{x} < 0,$ 

故 $h'(x)$ 在 $(0,1)$ 和 $(1,+\infty)$ 内都递减，

$x\in(0,1)$ 时， $h'(x)>h'(1)=0$ ，故 $h(x)$ 在 $(0,1)$ 递增， $h(x)<h(1)=0$ ，

故 $x \in (0,1)$ 时， $g'(x) < 0$ ， $g(x)$ 在 $(0,1)$ 递减，

而 $x \to 1$ 时， $g(x) \to 1$ 

故 $x \in (0,1)$ 时， $g(x) > 1$ ，故 $a \leq 1$ ，

$x\in(1,+\infty)$ 时， $h'(x)<h'(1)=0$ ，故 $h(x)$ 在 $(0,1)$ 递减， $h(x)<h(1)=0$ ，

故 $x \in (1, +\infty)$ 时， $g'(x) < 0$ ， $g(x)$ 在 $(1, +\infty)$ 递减，

而 $x \to 1$ 时， $g(x) \to 1$ 

故 $x \in (1, +\infty)$ 时， $g(x) > 1$ ，故 $a \geq 1$ ，

② x=1 时，显然成立.

综上： $a = 1$ 

【点评】本题考查了函数的单调性，最值问题，考查导数的应用以及函数恒成立问题，考查转化思想，分类讨论思想，是一道综合题.

【第05题】

（2019·南昌一模）已知函数 $f(x) = \mathrm{e}^{x}(-x + \ln x + a)$ （e为自然对数的底数，a为常数，且 $a \leq 1$ ）.

（1）判断函数 $f(x)$ 在区间(1,e)内是否存在极值点，并说明理由；

（2）若当 $a = \ln 2$ 时， $f(x) < k$ （ $k \in \mathbf{Z}$ ）恒成立，求整数 $k$ 的最小值.

【分析】（1）由题意结合导函数的符号考查函数是否存在极值点即可；

（2）由题意结合导函数研究函数的单调性，据此讨论实数 $k$ 的最小值即可.

【解答】解：（1） $f'(x)=\mathrm{e}^{x}\left(\ln x-x+\frac{1}{x}+a-1\right)$ ,

令 $g(x) = \ln x - x + \frac{1}{x} + a - 1, x \in (1, e)$ ，则 $f'(x) = e^x g(x)$ ，

$g^{\prime}(x) = -\frac{x^{2} - x + 1}{x^{2}} < 0$ 恒成立，所以 $g(x)$ 在 $(1,\mathbf{e})$ 上单调递减，

所以 $g(x) < g(1) = a - 1 \leq 0$ ，所以 $f'(x) = 0$ 在 $(1, e)$ 内无解.

所以函数 $f(x)$ 在区间 $(1, \mathrm{e})$ 内无极值点.

（2）当 $a = \ln 2$ 时， $f(x) = \mathrm{e}^x (-x + \ln x + \ln 2)$ ，定义域为 $(0, +\infty)$ ，

$f'(x)=\mathrm{e}^{x}\left(\ln x-x+\frac{1}{x}+\ln2-1\right)$ ，令 $h(x)=\ln x-x+\frac{1}{x}+\ln2-1$ ，

由（1）知， $h(x)$ 在 $(0,+\infty)$ 上单调递减，又 $h\left(\frac{1}{2}\right)=\frac{1}{2}>0,\quad h(1)=\ln2-1<0$ 

所以存在 $x_{1}\in\left(\frac{1}{2},1\right)$ ，使得 $h(x_{1})=0$ ，且当 $x\in(0,x_{1})$ 时， $h(x)>0$ ，即 $f'(x)>0$ ，

当 $x \in (x_1, +\infty)$ 时， $h(x) < 0$ ，即 $f'(x) < 0$ 。

所以 $f(x)$ 在 $(0, x_{1})$ 上单调递增，在 $(x_{1}, +\infty)$ 上单调递减，

所以 $f(x)_{\max}=f(x_{1})=\mathrm{e}^{x_{1}}\left(-x_{1}+\ln x_{1}+\ln2\right)$ .

由 $h\left(x_{1}\right) = 0$ 得 $\ln x_{1} - x_{1} + \frac{1}{x_{1}} +\ln 2 - 1 = 0$ ，即 $\ln x_1 - x_1 + \ln 2 = 1 - \frac{1}{x_1},$ 

所以 $f(x_{1})=\mathrm{e}^{x_{1}}\left(1-\frac{1}{x_{1}}\right)$ ， $x_{1}\in\left(\frac{1}{2},1\right)$ ,

令 $r(x) = \mathrm{e}^{x}\left(1 - \frac{1}{x}\right), x\in \left(\frac{1}{2},1\right)$ ，则 $r^\prime (x) = \mathrm{e}^x\left(\frac{1}{x^2} -\frac{1}{x} +1\right) > 0$ 恒成立，所以 $r(x)$ 在 $\left(\frac{1}{2}, 1\right)$ 上单调递增，所以 $-\sqrt{\mathrm{e}} = r\left(\frac{1}{2}\right) < r(x) < r(1) = 0$ ，所以 $f(x)_{\max} < 0$ ，又因为 $f\left(\frac{1}{2}\right) = \mathrm{e}^{\frac{1}{2}}\left(-\frac{1}{2} - \ln 2 + \ln 2\right) = -\frac{\sqrt{\mathrm{e}}}{2} > -1$ ，

所以 $-1 < f(x)_{\max} < 0$ ，所以若 $f(x) < k$ （ $k \in \mathbf{Z}$ ）恒成立，则 $k$ 的最小值为0.

【点评】本题主要考查导数研究函数的极值，导数研究函数的单调性，导数的综合运用等知识，属于中等题.

【题型二：不等式恒成立-双变量】

【第06题】

(2019·广元模拟) 已知函数 $f(x)=\frac{x}{1+x}-a\ln(1+x)$ （ $a\in R$ ）， $g(x)=x^{2}e^{mx}$ （ $m\in R$ ）.

（1）当 $a = 1$ 时，求函数 $f(x)$ 的最大值；

（2）若 $a < 0$ ，且对任意的 $x_{1}$ ， $x_{2} \in [0,2]$ ， $f(x_{1}) + 1 \geq g(x_{2})$ 恒成立，求实数 $m$ 的取值范围.

【分析】（1）求出函数的导数，得到函数的单调区间，求出函数的最大值即可；

（2）令 $\varphi (x) = f(x) + 1$ ，根据函数的单调性分别求出 $\varphi (x)$ 的最小值和 $g(x)$ 的最大值，得到关于 $m$ 的不等式，解出即可.

【解答】解：（1）函数 $f(x)$ 的定义域为 $(-1, +\infty)$ ，

当 a=1 时， $f'(x)=\frac{1}{(1+x)^{2}}-\frac{1}{1+x}=\frac{-x}{(1+x)^{2}}$ 

∴当 $x \in (-1,0)$ 时， $f'(x) > 0$ ，函数 $f(x)$ 在 $(-1,0)$ 上单调递增，

∴当 $x \in (0, +\infty)$ 时， $f'(x) < 0$ ，函数 $f(x)$ 在 $(0, +\infty)$ 上单调递减，

$$
\therefore f (x) _ {\max} = f (0) = 0.
$$

（2）令 $\varphi(x)=f(x)+1$ ，因为“对任意的 $x_{1}$ ， $x_{2}\in[0,2]$ ， $f(x_{1})+1\geq g(x_{2})$ 恒成立”，

所以对任意的 $x_{1}$ ， $x_{2}\in [0,2]$ ， $\varphi (x)_{\min}\geq g(x)_{\max}$ 成立，

由于 $\varphi'(x)=\frac{-ax-a+1}{(1+x)^{2}}$ ,

当 $a < 0$ 时，对 $\forall x \in [0,2]$ 有 $\varphi'(x) > 0$ ，从而函数 $\varphi(x)$ 在 $[0,2]$ 上单调递增，

所以 $\varphi(x)_{\min} = \varphi(0) = 1$ ,

$$
g ^ {\prime} (x) = 2 x \mathrm{e} ^ {m x} + x ^ {2} \mathrm{e} ^ {m x} \cdot m = (m x ^ {2} + 2 x) \mathrm{e} ^ {m x},
$$

当 $m = 0$ 时， $g(x) = x^2$ ， $x \in [0,2]$ 时， $g(x)_{\max} = g(2) = 4$ ，显然不满足 $g(x)_{\max} \leq 1$ ，

当 $m \neq 0$ 时，令 $g'(x) = 0$ 得 $x_{1} = 0$ ， $x_{2} = -\frac{2}{m}$ ，

①当 $-\frac{2}{m} \geq 2$ ，即 $-1 \leq m \leq 0$ 时，在 $[0,2]$ 上 $g'(x) \geq 0$ ，所以 $g(x)$ 在 $[0,2]$ 上单调递增，所以 $g(x)_{\max} = g(2) = 4e^{2m}$ ，只需 $4e^{2m} \leq 1$ ，得 $m \leq -\ln 2$ ，所以 $-1 \leq m \leq -\ln 2$ 。

②当 $0 < -\frac{2}{m} < 2$ ，即 $m < -1$ 时，在 $\left[0, -\frac{2}{m}\right]$ 上 $g'(x) \geq 0$ ， $g(x)$ 单调递增，在 $\left[-\frac{2}{m}, -2\right]$ 上 $g'(x) < 0$ ， $g(x)$ 单调递减，

所以 $g(x)_{\max} = g\left(\frac{2}{m}\right) = \frac{4}{m^2e^2}$ 

只需 $\frac{4}{m^2\mathrm{e}^2}\leq 1$ ，得 $m\leq -\frac{2}{\mathrm{e}}$ ，所以 $m <   - 1$ 

③当 $-\frac{2}{m} < 0$ ，即 $m > 0$ 时，显然在 $[0,2]$ 上 $g'(x) \geq 0$ ， $g(x)$ 单调递增，

所以 $g(x)_{\max} = g(2) = 4\mathrm{e}^{2m}$ ， $4\mathrm{e}^{2m} \leq 1$ 不成立.

综上所述，m 的取值范围是 $(-∞, -ln2]$ .

【点评】本题考查了函数的单调性、最值问题，考查导数的应用以及分类讨论思想，转化思想，属于难题.

【第07题】

(2019·濮阳一模) 已知函数 $f(x)=a\ln x+x^{b}$ （ $a\neq0$ ）.

（1）当 $b = 2$ 时，讨论函数 $f(x)$ 的单调性；

（2）当 $a + b = 0$ ， $b > 0$ 时，对任意 $x_{1}$ ， $x_{2}\in \left[\frac{1}{\mathbf{e}},\mathbf{e}\right]$ ，都有 $\left|f(x_1) - f(x_2)\right|\leq \mathbf{e} - 2$ 成立，求实数 $b$ 的取值范围.

【分析】（1）通过讨论 $a$ 的范围，求出函数的单调区间即可；

（2）原问题等价于 $f(x)_{\max} - f(x)_{\min} \leq e - 2$ 成立，可得 $f(x)_{\min} = f(1) = 1$ ，可得

$f(x)_{\max}=f(e)=-b+e^{b}$ ，即 $e^{b}-b-e+1\leq0$ ，

设 $\varphi (b) = \mathrm{e}^{b} - b - \mathrm{e} + 1$ （ $b > 0$ ），可得 $\varphi (b)$ 在 $(0, + \infty)$ 单调递增，且 $\varphi (1) = 0$ ，即可得不等式 $\mathrm{e}^b -b - \mathrm{e} + 1\leq 0$ 的解集.

【解答】解：（1）函数 $f(x)$ 的定义域为 $(0, +\infty)$ .

当 b=2 时， $f(x)=a\ln x+x^{2}$ ，所以 $f'(x)=\frac{2x^{2}+a}{x}$ .

①当 a > 0 时， $f'(x) > 0$ ，所以函数 $f(x)$ 在 $(0, +\infty)$ 上单调递增.

②当 a<0 时，令 $f'(x)=0$ ，解得： $x=\sqrt{-\frac{a}{2}}$ ，

当 $0 < x < \sqrt{-\frac{a}{2}}$ 时， $f'(x) < 0$ ，所以函数 $f(x)$ 在 $\left(0, \sqrt{-\frac{a}{2}}\right)$ 上单调递减；

当 $x > \sqrt{-\frac{a}{2}}$ 时， $f'(x) > 0$ ，所以函数 $f(x)$ 在 $\left(\sqrt{-\frac{a}{2}}, +\infty\right)$ 上单调递增.

综上所述，当 b=2，a>0 时，函数 $f(x)$ 在 $(0,+\infty)$ 上单调递增；

当 $b = 2$ ， $a <   0$ 时，函数 $f(x)$ 在 $\left(0,\sqrt{-\frac{a}{2}}\right)$ 上单调递减，在 $\left(\sqrt{-\frac{a}{2}}, + \infty\right)$ 上单调递增.

(2) $\because$ 对任意 $x_{1}$ , $x_{2} \in \left[\frac{1}{\mathrm{e}}, \mathrm{e}\right]$ , 有 $\left|f(x_{1}) - f(x_{2})\right| \leq \mathrm{e} - 2$ 成立,

$\therefore f(x)_{\max}-f(x)_{\min}\leq e-2$ 成立，

$\because a + b = 0, b > 0$ 时， $f(x) = -b \ln x + x^b$ .

$$
f ^ {\prime} (x) = - \frac {b}{x} + b x ^ {b - 1} = \frac {b (x ^ {b} - 1)}{x}.
$$

当 0 < x < 1 时， $f'(x) < 0$ ，当 x > 1 时， $f'(x) > 0$ ，

$\therefore f(x)$ 在 $\left[\frac{1}{\mathrm{e}}, 1\right]$ 单调递减，在 $[1, \mathrm{e}]$ 单调递增，

$$
f (x) _ {\min} = f (1) = 1, \quad f \left(\frac {1}{\mathrm{e}}\right) = b + \mathrm{e} ^ {- b}, \quad f (\mathrm{e}) = - b + \mathrm{e} ^ {b},
$$

设 $g(b)=f(e)-f\left(\frac{1}{e}\right)=e^{b}-e^{-b}-2b$ （b>0）， $g'(b)=e^{b}+e^{-b}-2>0$ .

$\therefore g(b)$ 在 $(0, +\infty)$ 递增，

$$
\therefore g (b) > g (0) = 0,
$$

$$
\therefore f (\mathrm{e}) > f \left(\frac {1}{\mathrm{e}}\right).
$$

可得 $f(x)_{\max} = f(e) = -b + e^{b}$ ,

$\therefore -b + e^{b} - 1 \leq e - 2$ ，即 $e^{b} - b - e + 1 \leq 0$ ，

设 $\varphi(b)=\mathrm{e}^{b}-b-\mathrm{e}+1\quad(b>0)$ ， $\varphi'(b)=\mathrm{e}^{b}-1>0$ 在 $b\in(0,+\infty)$ 恒成立.

$\therefore \varphi(b)$ 在 $(0,+\infty)$ 单调递增，且 $\varphi(1)=0$ ，

∴不等式 $e^{b}-b-e+1\leq0$ 的解集为 $(0,1]$ .

∴实数b的取值范围为 $(0,1]$ .

【点评】本题考查了导数的应用，考查了转化思想、运算能力，属于压轴题.

【第08题】

（2019·衡阳一模）已知 $f(x) = 4x + ax^2 - \frac{2}{3} x^3 (x \in \mathbf{R})$ ，且 $f(x)$ 在区间 $[-1, 1]$ 上是增函数.

（1）求实数 $a$ 的值组成的集合 $A$ ；

（2）设函数 $f(x)$ 的两个极值点为 $x_{1}$ 、 $x_{2}$ ，试问：是否存在实数 $m$ ，使得不等式

$m^2 + tm + 1 \geq |3x_1 - x_2|$ 对任意 $a \in A$ 及 $t \in [-1, 1]$ 恒成立？若存在，求 $m$ 的取值范围；若不存在，请说明理由.

【分析】（1）由 $f(x)$ 在区间 $[-1,1]$ 上是增函数．可得 $f'(x)=4+2ax-2x^{2}\geq0$ 在区间 $[-1,1]$ 上恒成立．可得 $f'(-1)\geq0,\quad f'(1)\geq0$ ，即可得出.

（2）函数 $f(x)$ 的两个极值点为 $x_{1}$ 、 $x_{2}$ ，可得 $x_{1} + x_{2} = a$ ，

$$
x _ {1} x _ {2} = - 2. \left| 3 x _ {1} - x _ {2} \right| = \left| 2 \left(x _ {1} - x _ {2}\right) + \left(x _ {1} + x _ {2}\right) \right| \leq 2 \left| x _ {1} - x _ {2} \right| + \left| x _ {1} + x _ {2} \right| = 2 \sqrt {a ^ {2} + 8} + | a |, a \in A,
$$

$h(a) = 2\sqrt{a^2 + 8} + |a|$ ， $a \in [-1,1]$ ，则 $h(a)$ 是偶函数，且在 $[0,1]$ 上单调递增，进而得出其最

大值为7． $g(t)=m^{2}+tm+1\geq\left|3x_{1}-x_{2}\right|$ 对任意 $a\in A$ 及 $t\in[-1,1]$ 恒成立，可得 $\left\{\begin{aligned}g(-1)\geq7\\ g(1)\geq7\end{aligned}\right.$ 

解得 m 范围即可得出.

【解答】解：（1）∵ $f(x)$ 在区间 $[-1,1]$ 上是增函数，

$\therefore f^{\prime}(x) = 4 + 2ax - 2x^{2}\geq 0$ 在区间 $[-1,1]$ 上恒成立.

$\therefore f^{\prime}(-1)=4-2a-2\geq0,\quad f^{\prime}(1)=4+2a-2\geq0$ ，解得 $-1\leq a\leq1$ 

$\therefore A = [-1, 1]$ . 

(2) 函数 $f(x)$ 的两个极值点为 $x_{1}$ 、 $x_{2}$ ，

$$
\therefore x _ {1} + x _ {2} = a, \quad x _ {1} x _ {2} = - 2.
$$

$$
\therefore \left| 3 x _ {1} - x _ {2} \right| = \left| 2 \left(x _ {1} - x _ {2}\right) + \left(x _ {1} + x _ {2}\right) \right| \leq 2 \left| x _ {1} - x _ {2} \right| + \left| x _ {1} + x _ {2} \right| = 2 \sqrt {a ^ {2} + 8} + | a |,
$$

∵ $a \in A$ ，设 $h(a) = 2\sqrt{a^{2} + 8} + |a|$ ， $a \in [-1, 1]$ ，

则 $h(a)$ 是偶函数，且在 $[0,1]$ 上单调递增.

$\therefore \left|3x_{1} - x_{2}\right|$ 的最大值为 $h(1) = 7$ ：

设 $g(t)=m^{2}+tm+1=mt+m^{2}+1,\quad t\in[-1,1]$ ,

$g(t) \geq |3x_1 - x_2|$ 对任意 $a \in A$ 及 $t \in [-1, 1]$ 恒成立，则 $\left\{ \begin{array}{l} g(-1) \geq 7 \\ g(1) \geq 7 \end{array} \right.$ ，解得 $m \leq -3$ 或 $m \geq 3$ 。

∴ 存在实数 $m \leq -3$ 或 $m \geq 3$ ，使得不等式 $m^{2} + tm + 1 \geq \left|3x_{1} - x_{2}\right|$ 对任意 $a \in A$ 及 $t \in [-1,1]$ 恒成立.

【点评】本题考查了利用导数研究函数的单调性、方程与不等式的解法、转化方法、分类讨论方法，考查了推理能力与计算能力，属于难题.

【第09题】

(2018•呼和浩特一模) 已知函数 $f(x)=\ln x$ ， $g(x)=\frac{1}{2}x^{2}-bx$ （b 为常数）.

（1）当 $b = 4$ 时，讨论函数 $h(x) = f(x) + g(x)$ 的单调性；

（2） $b \geq 2$ 时，如果对于 $\forall x_{1}, x_{2} \in (1,2]$ ，且 $x_{1} \neq x_{2}$ ，都有 $\left|f(x_{1}) - f(x_{2})\right| < \left|g(x_{1}) - g(x_{2})\right|$ 成立，求实数 $b$ 的取值范围.

【分析】（1）先求导，再根据导数和函数的单调性关系即可求出，

（2）令 $\varphi (x) = f(x) + g(x)$ ，则问题等价于函数 $\varphi (x)$ 在区间 $[1,2]$ （1，2]上单调递减，即等价于 $\varphi^{\prime}(x) = \frac{1}{x} +x - b\leq 0$ 在区间 $[1,2]$ 上恒成立，所以得 $b\geq \frac{1}{x} +x$ ，求出即可.

【解答】解：（1） $h(x) = \ln x + \frac{1}{2} x^2 - bx$ 的定义域为 $(0, +\infty)$ ，

当 b=4 时， $h(x)=\ln x+\frac{1}{2}x^{2}-4x$ ，

$$
h ^ {\prime} (x) = \frac {1}{x} + x - 4 = \frac {x ^ {2} - 4 x + 1}{x},
$$

令 $h'(x)=0$ ，解得 $x_{1}=2-\sqrt{3}$ ， $x_{2}=2+\sqrt{3}$ ，当 $x\in(2-\sqrt{3},2+\sqrt{3})$ 时， $h'(x)<0$ ，

当 $x \in (0, 2 - \sqrt{3})$ 或 $(2 + \sqrt{3}, +\infty)$ 时， $h'(x) > 0$ 

所以， $h(x)$ 在 $\left(0,2 - \sqrt{3}\right)$ 和 $\left(2 + \sqrt{3}, + \infty\right)$ 单调递增；在 $\left(2 - \sqrt{3},2 + \sqrt{3}\right)$ 单调递减.

(2) 因为 $f(x)=\ln x$ 在区间 $(1,2]$ 上单调递增，

当 $b \geq 2$ 时， $g(x) = \frac{1}{2} x^2 - bx$ 在区间 $(1,2]$ 上单调递减，

不妨设 $x_{1} > x_{2}$ ，则 $\left|f(x_1) - f(x_2)\right| <   \left|g(x_1) - g(x_2)\right|$ 等价于 $f(x_{1}) + g(x_{1}) <   f(x_{2}) + g(x_{2})$ 

令 $\varphi (x) = f(x) + g(x)$ ，则问题等价于函数 $\varphi (x)$ 在区间(1,2]上单调递减，

即等价于 $\varphi'(x) = \frac{1}{x} + x - b \leq 0$ 在区间 $(1,2]$ 上恒成立，

所以得 $b \geq \frac{1}{x} + x$ 在区间 $(1,2]$ 上恒成立，

因为 $y = \frac{1}{x} + x$ 在 $(1,2]$ 上单调递增，

所以 $y_{\max}=\frac{1}{2}+2=\frac{5}{2}$ ,

所以得 $b \geq \frac{5}{2}$ .

【点评】本题考查了导数研究函数的单调性以及根据函数的增减性得到函数的最值，理解等价转化思想的运用，属于中档题.

【第10题】

（2018·邕宁区校级模拟）设函数 $f(x) = x - \frac{ae^x}{x}$ ， $a \in \mathbf{R}$ 且 $a \neq 0$ ，e为自然对数的底数.

（1）求函数 $y=\frac{f(x)}{x}$ 的单调区间；

（2）若 $a = \frac{1}{\mathrm{e}}$ ，当 $0 < x_{1} < x_{2}$ 时，不等式 $f(x_{1}) - f(x_{2}) > \frac{m(x_{2} - x_{1})}{x_{1}x_{2}}$ 恒成立，求实数 $m$ 的取值范围.

【分析】（1）求出函数 y 的导数 $y'$ ，利用导数判断函数 y 的单调性与单调区间；

(2) $0 < x_{1} < x_{2}$ 时， $f(x_{1}) - f(x_{2}) > \frac{m(x_{2} - x_{1})}{x_{1}x_{2}}$ 等价于 $f(x_{1}) - \frac{m}{x_{1}} > f(x_{2}) - \frac{m}{x_{2}}$ ；

构造函数 $g(x) = f(x) - \frac{m}{x}$ ，由 $g(x)$ 在 $(0, +\infty)$ 上为减函数，得出 $g'(x) \leq 0$ ，

再利用构造函数求最值法求出 $m$ 的取值范围.

【解答】解：（1）函数 $y=\frac{f(x)}{x}=1-\frac{ae^{x}}{x^{2}}$ ,

$$
\therefore y ^ {\prime} = \frac {a \mathrm{e} ^ {x} \cdot 2 x - x ^ {2} \cdot a \mathrm{e} ^ {x}}{x ^ {4}} = \frac {a \mathrm{e} ^ {x} (2 - x)}{x ^ {3}}
$$

①当 a > 0 时，由 $y' > 0$ 得 0 < x < 2，由 $y' < 0$ 得 x < 0 或 x > 2；

②当 a<0 时，由 $y^{\prime}>0$ 得 x<0 或 x>2，由 $y^{\prime}<0$ 得 0<x<2.

综上：①当 a > 0 时，函数 $y = \frac{f(x)}{x}$ 的增区间为 $(0, 2)$ ，减区间为 $(-\infty, 0)$ ， $(2, +\infty)$ ;

②当 $a < 0$ 时，函数 $y = \frac{f(x)}{x}$ 的增区间为 $(- \infty, 0)$ ， $(2, +\infty)$ ，减区间为 $(0, 2)$ .

（2）当 $0 < x_{1} < x_{2}$ 时， $f(x_{1}) - f(x_{2}) > \frac{m(x_{2} - x_{1})}{x_{1}x_{2}}$ 等价于 $f(x_{1}) - \frac{m}{x_{1}} > f(x_{2}) - \frac{m}{x_{2}}$ 

即函数 $g(x) = f(x) - \frac{m}{x} = x - \frac{\mathrm{e}^x}{\mathrm{e}x} -\frac{m}{x}$ 在 $(0, + \infty)$ 上为减函数，

$$
g ^ {\prime} (x) = 1 - \frac {(x - 1) \mathrm{e} ^ {x - 1}}{x ^ {2}} + \frac {m}{x ^ {2}} = \frac {x ^ {2} - (x - 1) \mathrm{e} ^ {x - 1} + m}{x ^ {2}} \leq 0
$$

$$
\therefore m \leq (x - 1) \mathrm{e} ^ {x - 1} - x ^ {2};
$$

令 $h(x)=(x-1)e^{x-1}-x^{2}$ ,

则 $h'(x) = x \mathrm{e}^{x-1} - 2x = x \left( \mathrm{e}^{x-1} - 2 \right)$ ,

由 $h'(x)=0$ 得 $x=\ln2e$ ;

当 $x \in (0, \ln 2e)$ 时， $h'(x) < 0$ ， $h(x)$ 为减函数；

当 $x \in (\ln 2e, +\infty)$ 时， $h'(x) > 0$ ， $h(x)$ 为增函数.

∴ $h(x)$ 的最小值为 $h(\ln 2e)=(\ln 2e-1)e^{\ln 2e-1}-(\ln 2e)^{2}=2\ln 2-\left(\ln 2+1\right)^{2}=-\ln^{2}2-1$ ;

$$
\therefore m \leq - \ln^ {2} 2 - 1
$$

∴ m 的取值范围是 $\left(-\infty, -\ln^{2}2 - 1\right]$ .

【点评】本题考查了利用导数研究函数的单调性与最值问题，也考查了不等式恒成立问题，是综合题.

【第11题】

(2019·福州一模) 已知函数 $f(x)=\frac{x}{1+x}-a\ln(1+x)$ （ $a\in R$ ）， $g(x)=x^{2}e^{mx+1}-e^{2}$ .

（1）求函数 $f(x)$ 的单调区间；

（2）若 $a < 0$ ， $\forall x_{1}$ ， $x_{2}\in [0,e]$ ，不等式 $f(x_{1})\geq g(x_{2})$ 恒成立，求实数 $m$ 的取值范围.

【分析】（1）求出函数的导数，通过讨论 a 的范围，求出函数的单调区间即可；

（2）问题等价于“对任意 $x \in [0, \mathrm{e}]$ ， $f(x)_{\min} \geq g(x)_{\max}$ 恒成立”，根据函数的单调性求出函数的最值，得到关于 $m$ 的不等式，解出即可.

【解答】解：（1）因为 $f(x) = \frac{x}{1 + x} - a\ln (1 + x)$ ， $x > -1$ ，

所以 $f'(x)=\frac{-ax-a+1}{(x+1)^{2}}$ ,

当 $a \leq 0$ 时， $f'(x) > 0$ ，所以函数 $f(x)$ 的单调递增区间为 $(-1, +\infty)$ .

当 a > 0 时，由 $\left\{\begin{aligned}f'(x) &>0 \\ x &>-1\end{aligned}\right.$ ，得： $-1 < x < -1 + \frac{1}{a}$ ;

由 $\left\{\begin{aligned}f'(x)<0\\ x>-1\end{aligned}\right.$ ，得 $x> -1 + \frac{1}{a}$ ;

所以函数 $f(x)$ 的单调递增区间是 $\left(-1, -1 + \frac{1}{a}\right)$ ; 递减区间是 $\left(-1 + \frac{1}{a}, +\infty\right)$ .

综上所述，当 $a \leq 0$ 时，函数 $f(x)$ 的单调递增区间为 $(-1, +\infty)$ .

当 $a > 0$ 时，函数 $f(x)$ 的单调递增区间是 $\left(-1, -1 + \frac{1}{a}\right)$ ；递减区间是 $\left(-1 + \frac{1}{a}, +\infty\right)$ .

（2）若 $a < 0$ ， $\forall x_{1}$ ， $x_{2}\in [0,e]$ ，不等式 $f(x_{1})\geq g(x_{2})$ 恒成立，等价于“对任意 $x\in [0,\mathrm{e}]$ 

$f(x)_{\min} \geq g(x)_{\max}$ 恒成立”.

当 $a < 0$ 时，由（1）知，函数 $f(x)$ 在 $[0, e]$ 单调递增，

所以 $f(x)_{\min}=f(0)=0$ .

$$
g ^ {\prime} (x) = x (m x + 2) \mathrm{e} ^ {m x + 1},
$$

①当 $m \geq 0$ 时，由 $0 \leq x \leq e$ ，得 $g'(x) \geq 0$ ，知函数 $g(x)$ 在 $[0, e]$ 单调递增，

所以 $g(x)_{\max} = g(e) = e^{me + 3} - e^2 >0$ ，不符合题意.

当 $m < 0$ 时，令 $g'(x) = 0$ 得， $x = 0$ 或 $x = -\frac{2}{m}$ .

②当 $-\frac{2}{\mathrm{e}} \leq m < 0$ ，即 $-\frac{2}{m} \geq \mathrm{e}$ 时，在 $[0, \mathrm{e}]$ 上， $g'(x) \geq 0$ ，

所以 $g(x)$ 在 $[0, \mathrm{e}]$ 上单调递增，

所以 $g(x)_{\max}=g(e)=e^{me+3}-e^{2}$ ,

只需满足： $e^{me+3}-e^{2}\leq0$ ，即 $m\leq-\frac{1}{e}$ 

所以 $-\frac{2}{\mathrm{e}} \leq m \leq -\frac{1}{\mathrm{e}}$ 

③当 $m < -\frac{2}{\mathrm{e}}$ ，即 $0 < -\frac{2}{m} < \mathrm{e}$ 时，

在 $\left[0, -\frac{2}{m}\right]$ 上， $g'(x) \geq 0$ ，所以 $g(x)$ 在 $\left[0, -\frac{2}{m}\right]$ 单调递增，

在 $\left[-\frac{2}{m},\mathrm{e}\right]$ 上， $g^{\prime}(x)\leq 0$ ，所以 $g(x)$ 在 $\left[-\frac{2}{m},\mathrm{e}\right]$ 单调递减，

所以 $g(x)_{\max}=g\left(-\frac{2}{m}\right)=\frac{4}{\mathrm{e}m^{2}}-\mathrm{e}^{2}\leq0$ 

所以 $m^2 \geq \frac{4}{\mathrm{e}^3}$ ，得 $m \leq -\sqrt{\frac{4}{\mathrm{e}^3}}$ ，又因为 $-\sqrt{\frac{4}{\mathrm{e}^3}} > -\frac{2}{\mathrm{e}}$ ，所以 $m < -\frac{2}{\mathrm{e}}$ 。

综上所述，实数 $m$ 的取值范围为 $\left(-\infty, -\frac{1}{\mathrm{e}}\right]$ .

【点评】本题考查了函数的单调性，最值问题，考查导数的应用以及分类讨论思想，考查转化思想，是一道综合题.

【第12题】

(2019·株洲一模) 已知函数 $f(x)=4x^{2}-4x+m\ln(2x)$ ，其中 m 为大于零的常数.

（1）讨论 $y = f(x)$ 的单调区间；

（2）若 $y = f(x)$ 存在两个极值点 $x_{1}$ ， $x_{2}$ （ $x_{1} < x_{2}$ ），且不等式 $f(x_{1}) \geq ax_{2}$ 恒成立，求实数 $a$ 的取值范围.

【分析】（1）求出函数的导数，通过讨论 m 的范围，求出函数的单调区间即可；

（2）问题转化为 $a \leq \frac{f(x_1)}{x_2} = 2(1 - 2x_1) - \frac{2}{1 - 2x_1} + 8x_1\ln (2x_1)$ ，设 $t = 2x_1$ ， $0 < t < \frac{1}{2}$ ，令

$h(t)=2(1-t)-\frac{2}{1-t}+4t\ln t\quad(0<t<\frac{1}{2})$ ，根据函数的单调性求出a的范围即可.

【解答】解：（1） $f'(x)=\frac{8x^{2}-4x+m}{x}$ （x>0），

① $m \geq \frac{1}{2}$ 时， $f'(x) \geq 0$ ， $f(x)$ 在 $(0, +\infty)$ 递增；

② 0 < m < $\frac{1}{2}$ 时，设方程 $8x^{2} - 4x + m = 0$ 的两根为 $x_{1}$ ， $x_{2}$ ，

则 $x_{1} = \frac{1 - \sqrt{1 - 2m}}{4}$ ， $x_{2} = \frac{1 + \sqrt{1 - 2m}}{4}$ 

$$
\therefore 0 <   x _ {1} <   \frac {1}{4}, \quad \frac {1}{4} <   x _ {2} <   \frac {1}{2}
$$

$\therefore f(x)$ 在 $(0, x_1)$ 递增，在 $(x_1, x_2)$ 递减，在 $(x_2, +\infty)$ 递增；

（2）由（1）可知， $0<m<\frac{1}{2}$ 且 $x_{1}+x_{2}=\frac{1}{2}$ ， $x_{1}\cdot x_{2}=\frac{m}{8}$ ，

由 $f(x_{1})\geq ax_{2}$ ，故 $a\leq \frac{f(x_1)}{x_2}$ 

$$
\frac {f \left(x _ {1}\right)}{x _ {2}} = 2 \left(1 - 2 x _ {1}\right) - \frac {2}{1 - 2 x _ {1}} + 8 x _ {1} \ln \left(2 x _ {1}\right),
$$

设 $t = 2x_{1}$ ， $0 < t < \frac{1}{2}$ ，令 $h(t) = 2(1 - t) - \frac{2}{1 - t} + 4t\ln t$ （ $0 < t < \frac{1}{2}$ ），

$$
h ^ {\prime} (t) = 2 \left[ 1 - \frac {1}{(1 - t) ^ {2}} + 2 \ln t \right],
$$

当 $0 < t < \frac{1}{2}$ 时， $\left[1 - \frac{1}{(1 - t)^2} + 2\ln t\right] < 0$ 

故 $h(t)$ 在 $\left(0, \frac{1}{2}\right)$ 递减，故 $h(t) > h\left(\frac{1}{2}\right) = -3 - 2\ln 2$ 

综上， $a\in (-\infty , - 3 - 2\ln 2]$ 时， $f(x_{1})\geq ax_{2}$ 恒成立.

【点评】本题考查了函数的单调性，最值问题，考查导数的应用以及分类讨论思想，转化思想，是一道综合题.

【第13题】

(2018·陆川县校级模拟) 已知函数 $f(x)=\frac{a+1}{2}x^{2}-ax-\ln x$ ( $a \in R$ ).

（1）当 $a = -3$ 时，求 $f(x)$ 的单调递减区间；

（2）对任意的 $a \in (-3, -2)$ ，及任意的 $x_{1}$ ， $x_{2} \in [1, 2]$ ，恒有 $\left|f(x_{1}) - f(x_{2})\right| < \ln 2 - ta$ 成立，求实数 $t$ 的取值范围.

【分析】（1）求导函数，利用 $f'(x) < 0$ ，确定函数单调减区间；

（2）确定 $f(x)$ 在 $[1,2]$ 上单调递减，可得 $f(x)$ 的最大值与最小值，进而利用分离参数法，可得 $t > \frac{3}{2a} + \frac{1}{2}$ 对 $a \in (-3, -2)$ 恒成立，从而可求实数 $t$ 的取值范围.

【解答】解：（1） $f(x)=-x^{2}+3x-\ln x$ 

$$
\therefore f ^ {\prime} (x) = - 2 x + 3 - \frac {1}{x} = \frac {(x - 1) (2 x - 1)}{x}
$$

令 $f^{\prime}(x) < 0$ ，解得 $0 < x < \frac{1}{2}$ 或 $x > 1$ 

∴ $f(x)$ 的递减区间为 $\left(0, \frac{1}{2}\right)$ ， $(1, +\infty)$ ;

(2) $f'(x) = (a + 1)x - a - \frac{1}{x} = \frac{(x - 1)[(a + 1)x + 1]}{x}$ , 

由 $a \in (-3, -2)$ ，知 $-\frac{1}{a + 1} \in \left(\frac{1}{2}, 1\right)$ ，

$\therefore f(x)$ 在区间 $[1,2]$ 上递减，

$\therefore f(1) - f(2) < \ln 2 - ta$ ，即 $-\frac{a}{2} - \frac{3}{2} + \ln 2 < \ln 2 - ta$ ，即 $(2t - 1)a < 3$ 

即 $t > \frac{3}{2a} +\frac{1}{2}$ 对 $a\in (-3, - 2)$ 恒成立，

$\because y=\frac{3}{2a}+\frac{1}{2}$ 在区间 $(-3,-2)$ 上为减函数，

$\therefore y < -\frac{1}{2} + \frac{1}{2} = 0$ 

$\therefore t \geq 0$ . 

【点评】本题考查利用导数研究函数的极值、单调性和最值问题，恒成立问题，转化为函数的最值问题，体现了转化的思想，属中档题.

【第14题】

(2018•麒麟区校级模拟) 已知函数 $f(x)=a\ln x+(1-a)x+\frac{1}{x}$ （ $a\in R$ ）.

(1) a > 1 时，求函数 $f(x)$ 的单调区间；

（2）设 $\exists m$ ， $n\in [1,3]$ ，使不等式 $\left|f(m) - f(n)\right| > (k + \ln 3)(2 - a) - 2\ln 3$ 对任意的 $a\in (2,4)$ 恒成立，求实数 $k$ 的取值范围.

【分析】（1）已知函数定义域为 $(0,+\infty)$ ， $f'(x)=\frac{a}{x}-\frac{1}{x^{2}}+1-a=\frac{(1-a)x^{2}+ax-1}{x^{2}}=$ 

$\frac{(x - 1)\left[(1 - a)x + 1\right]}{x^2}$ ，对 $a$ 分类讨论即可得出单调性.

（2）由（1）知，当 $a \in (2,4)$ 时， $f(x)$ 在 $(1, +\infty)$ 上递减，当 $x \in [1,3]$ 时，

$f(x)_{\max} = f(1) = 2 - a$ ， $f(x)_{\min} = f(3) = a\ln 3 - 3a + \frac{10}{3}$ ，原问题等价于：对任意的 $a\in (2,4)$ ，恒有 $(k + \ln 3)(2 - a) - 2\ln 3 <   2 - a - \left(a\ln 3 - 3a + \frac{10}{3}\right)$ 成立，即 $k > \frac{4 - 6a}{3(a - 2)} = -2 - \frac{8}{3(a - 2)}$ ，利用其单调性即可得出.

【解答】解：（1）已知函数定义域为 $(0, +\infty)$ ，

$$
f ^ {\prime} (x) = \frac {a}{x} - \frac {1}{x ^ {2}} + 1 - a = \frac {(1 - a) x ^ {2} + a x - 1}{x ^ {2}} = \frac {(x - 1) [ (1 - a) x + 1 ]}{x ^ {2}},
$$

已知 a > 1，令 $f'(x) = 0$ ，解得 $x_{1} = 1$ ， $x_{2} = \frac{1}{a - 1}$ ，

当 a=2 时，得 $x_{1}=1=x_{2}$ ， $f'(x)\leq0$ ， $f(x)$ 在 $(0,+\infty)$ 上递减；

当 $1 < a < 2$ 时， $x_{2} > x_{1} = 1$ 

$\therefore f(x)$ 在 $(0,1)$ 上递减，在 $\left(1, \frac{1}{a - 1}\right)$ 上递增，在 $\left(\frac{1}{a - 1}, +\infty\right)$ 上递减，

当 a > 2 时， $x_{1} = 1 > x_{2}$ ，

$\therefore f(x)$ 在 $\left(0, \frac{1}{a - 1}\right)$ 上递减，在 $\left(\frac{1}{a - 1}, 1\right)$ 上递增，在 $(1, +\infty)$ 上递减.

（2）由（1）知，当 $a \in (2,4)$ 时， $f(x)$ 在 $(1, +\infty)$ 上递减，

当 $x \in [1,3]$ 时， $f(x)_{\max} = f(1) = 2 - a$ ， $f(x)_{\min} = f(3) = a \ln 3 - 3a + \frac{10}{3}$ ，原问题等价于：对任意的 $a \in (2,4)$ ，恒有 $(k + \ln 3)(2 - a) - 2\ln 3 < 2 - a - \left(a\ln 3 - 3a + \frac{10}{3}\right)$ 成立，即 $k > \frac{4 - 6a}{3(a - 2)} = -2 - \frac{8}{3(a - 2)}$ ，当 $a = 4$ 时， $\frac{4 - 6a}{3(a - 2)}$ 取得最大值 $-\frac{10}{3}$ ， $\therefore k \geq -\frac{10}{3}$ .

【点评】本题考查了利用导数研究函数的单调性、方程与不等式的解法、分类讨论方法、等价转化方法，考查了推理能力与计算能力，属于难题.

【题型三：等式恒成立存在性问题】

【第15题】

(2014·天津) 已知函数 $f(x)=x^{2}-\frac{2}{3}ax^{3}$ (a>0), $x \in R$ .

（1）求 $f(x)$ 的单调区间和极值；

（2）若对于任意的 $x_{1} \in (2, +\infty)$ ，都存在 $x_{2} \in (1, +\infty)$ ，使得 $f(x_{1}) \cdot f(x_{2}) = 1$ ，求 $a$ 的取值范围.

【分析】（1）求导数，利用导数的正负，可得 $f(x)$ 的单调区间，从而求出函数的极值；

（2）由 $f(0) = f\left(\frac{3}{2a}\right) = 0$ 及（1）知，当 $x \in \left(0, \frac{3}{2a}\right)$ 时， $f(x) > 0$ ；当 $x \in \left(\frac{3}{2a}, +\infty\right)$ 时， $f(x) < 0$ 。设集合 $A = \{f(x) | x > 2\}$ ，集合 $B = \left\{\frac{1}{f(x)} | x > 1, f(x) \neq 0\right\}$ ，则对于任意的 $x_1 \in (2, +\infty)$ ，都存在 $x_2 \in (1, +\infty)$ ，使得 $f(x_1) \cdot f(x_2) = 1$ ，等价于 $A \subseteq B$ ，分类讨论，即可求 $a$ 的取值范围。

【解答】解：（1） $f'(x)=2x-2ax^{2}=2x(1-ax)$ ，令 $f'(x)=0$ ，解得x=0或 $x=\frac{1}{a}$ .

当 $x$ 变化时， $f'(x)$ ， $f(x)$ 的变化情况如下表：

<table><tr><td>x</td><td>(-∞,0)</td><td>0</td><td>(0,1/a)</td><td><eq>\frac{1}{a}</eq></td><td>(1/a,+∞)</td></tr><tr><td>f&#x27;(x)</td><td>-</td><td>0</td><td>+</td><td>0</td><td>-</td></tr><tr><td>f(x)</td><td>递减</td><td>0</td><td>递增</td><td><eq>\frac{1}{3a^2}</eq></td><td>递减</td></tr></table>

所以， $f(x)$ 的单调递减区间为： $(-\infty ,0)$ 和 $\left(\frac{1}{a}, + \infty\right)$ ，单调递增区间为 $\left(0,\frac{1}{a}\right)$ 当 $x = 0$ 时，有极小值 $f(0) = 0$ ，当 $x = \frac{1}{a}$ 时，有极大值 $f\left(\frac{1}{a}\right) = \frac{1}{3a^2}$ 

（2）由 $f(0) = f\left(\frac{3}{2a}\right) = 0$ 及（1）知，当 $x \in \left(0, \frac{3}{2a}\right)$ 时， $f(x) > 0$ ；当 $x \in \left(\frac{3}{2a}, +\infty\right)$ 时， $f(x) < 0$ 。

设集合 $A = \{f(x)|x > 2\}$ ，集合 $B = \left\{\frac{1}{f(x)} |x > 1, f(x) \neq 0\right\}$ ，则对于任意的 $x_{1} \in (2, +\infty)$ ，都存在 $x_{2} \in (1, +\infty)$ ，使得 $f(x_{1}) \cdot f(x_{2}) = 1$ ，等价于 $A \subseteq B$ ，显然 $A \neq \emptyset$ ，

下面分三种情况讨论：

①当 $\frac{3}{2a} > 2$ ，即 $0 < a < \frac{3}{4}$ 时，由 $f\left(\frac{3}{2a}\right) = 0$ 可知， $0 \in A$ ，而 $0 \notin B$ ， $\therefore A$ 不是 $B$ 的子集；

②当 $1 \leq \frac{3}{2a} \leq 2$ ，即 $\frac{3}{4} \leq a \leq \frac{3}{2}$ 时， $f(2) \leq 0$ ，且 $f(x)$ 在 $(2, +\infty)$ 上单调递减，故 $A = (-\infty, f(2))$ ， $\therefore A \subseteq (-\infty, 0)$ ；由 $f(1) \geq 0$ ，有 $f(x)$ 在 $(1, +\infty)$ 上的取值范围包含 $(- \infty, 0)$ ，即 $(- \infty, 0) \subseteq B$ ， $\therefore A \subseteq B$ ；

③当 $\frac{3}{2a}<1$ ，即 $a>\frac{3}{2}$ 时，有 $f(1)<0$ ，且 $f(x)$ 在 $(1,+\infty)$ 上单调递减，故 $B=\left(\frac{1}{f(1)},0\right)$ ， $A=\left(-\infty,f(2)\right)$ ，∴A不是B的子集.

$$
\left[ \frac {3}{4}, \frac {3}{2} \right]
$$

【点评】利用导数可以求出函数的单调区间和极值；解决取值范围问题，很多时候要进行等价转化，分类讨论.

【题型四：不等式的证明-单变量】

【第16题】

(2018 新课标 I) 已知函数 $f(x) = ae^{x} - \ln x - 1$ .

（1）设 $x = 2$ 是 $f(x)$ 的极值点，求 $a$ ，并求 $f(x)$ 的单调区间；

（2）证明：当 $a \geq \frac{1}{\mathrm{e}}$ 时， $f(x) \geq 0$ 。

【分析】（1）推导出 $x > 0$ ， $f^{\prime}(x) = ae^{x} - \frac{1}{x}$ ，由 $x = 2$ 是 $f(x)$ 的极值点，解得 $a = \frac{1}{2\mathrm{e}^2}$ ，从而 $f(x) = \frac{1}{2\mathrm{e}^2}\mathrm{e}^x -\ln x - 1$ ，进而 $f^{\prime}(x) = \frac{1}{2\mathrm{e}^{2}}\mathrm{e}^{x} - \frac{1}{x}$ ，由此能求出 $f(x)$ 的单调区间.

（2）当 $a \geq \frac{1}{\mathrm{e}}$ 时， $f(x) \geq \frac{\mathrm{e}^x}{\mathrm{e}} - \ln x - 1$ ，设 $g(x) = \frac{\mathrm{e}^x}{\mathrm{e}} - \ln x - 1$ ，则 $g'(x) = \frac{\mathrm{e}^x}{\mathrm{e}} - \frac{1}{x}$ ，由此利用导数性质能证明当 $a \geq \frac{1}{\mathrm{e}}$ 时， $f(x) \geq 0$ 。

【解答】解：（1）∵函数 $f(x)=ae^{x}-\ln x-1$ .

∴ x > 0, $f'(x) = ae^{x} - \frac{1}{x}$ , 

$\because x=2$ 是 $f(x)$ 的极值点，

∴ $f'(2)=ae^{2}-\frac{1}{2}=0$ ，解得 $a=\frac{1}{2e^{2}}$ ，

$$
\therefore f (x) = \frac {1}{2 \mathrm{e} ^ {2}} \mathrm{e} ^ {x} - \ln x - 1, \quad \therefore f ^ {\prime} (x) = \frac {1}{2 \mathrm{e} ^ {2}} \mathrm{e} ^ {x} - \frac {1}{x},
$$

当 0 < x < 2 时， $f'(x) < 0$ ，当 x > 2 时， $f'(x) > 0$ ，

∴ $f(x)$ 在 $(0,2)$ 单调递减，在 $(2,+\infty)$ 单调递增.

（2）证明：当 $a \geq \frac{1}{\mathrm{e}}$ 时， $f(x) \geq \frac{\mathrm{e}^x}{\mathrm{e}} - \ln x - 1$ 

设 $g(x) = \frac{\mathrm{e}^x}{\mathrm{e}} -\ln x - 1$ ，则 $g^{\prime}(x) = \frac{\mathrm{e}^{x}}{\mathrm{e}} -\frac{1}{x}$ 

由 $g'(x)=\frac{\mathrm{e}^{x}}{\mathrm{e}}-\frac{1}{x}=0$ ，得 x=1 ，

当 0 < x < 1 时， $g'(x) < 0$ ，

当 x > 1 时， $g'(x) > 0$ ，

∴ x=1 是 $g(x)$ 的最小值点，

故当 $x > 0$ 时， $g(x) \geq g(1) = 0$ 

∴当 $a \geq \frac{1}{e}$ 时， $f(x) \geq 0$ .

【点评】本题考查函数的单调性、导数的运算及其应用，同时考查逻辑思维能力和综合应用能力，是中档题.

【第17题】

(2018 新课标III) 已知函数 $f(x)=\frac{ax^{2}+x-1}{e^{x}}$ .

（1）求曲线 $y = f(x)$ 在点 $(0, -1)$ 处的切线方程；

(2) 证明：当 $a \geq 1$ 时， $f(x) + e \geq 0$ .

【分析】（1） $f'(x)=\frac{(2ax+1)e^{x}-(ax^{2}+x-1)e^{x}}{\left(e^{x}\right)^{2}}$ 

由 $f'(0)=2$ ，可得切线斜率 k=2，即可得到切线方程.

(2) 可得 $f'(x)=\frac{(2ax+1)e^{x}-(ax^{2}+x-1)e^{x}}{\left(e^{x}\right)^{2}}=-\frac{(ax+1)(x-2)}{e^{x}}$ 。可得 $f(x)$ 在 $\left(-\infty,-\frac{1}{a}\right)$ 

$(2, + \infty)$ 递减，在 $\left(-\frac{1}{a}, 2\right)$ 递增，注意到 $a \geq 1$ 时，函数 $g(x) = ax^2 + x - 1$ 在 $(2, + \infty)$ 单调递增，且 $g(2) = 4a + 1 > 0$ 。只需 $f(x)_{\min} \geq -e$ ，即可。

【解答】解：（1） $f'(x)=\frac{(2ax+1)e^{x}-(ax^{2}+x-1)e^{x}}{(e^{x})^{2}}=-\frac{(ax+1)(x-2)}{e^{x}}$ 

∴ $f'(0)=2$ ，即曲线 $y=f(x)$ 在点 $(0,-1)$ 处的切线斜率 k=2，

∴曲线 $y = f(x)$ 在点 $(0, -1)$ 处的切线方程方程为 $y - (-1) = 2x$ .

即 2x - y - 1 = 0 为所求.

（2）证明：函数 $f(x)$ 的定义域为： $\mathbf{R}$ 

可得 $f^{\prime}(x) = \frac{(2ax + 1)\mathrm{e}^{x} - (ax^{2} + x - 1)\mathrm{e}^{x}}{(\mathrm{e}^{x})^{2}} = -\frac{(ax + 1)(x - 2)}{\mathrm{e}^{x}}.$ 

令 $f'(x)=0$ ，可得 $x_{1}=2$ ， $x_{2}=-\frac{1}{a}<0$ ，

当 $x \in \left(-\infty, -\frac{1}{a}\right)$ 时， $f'(x) < 0$ ，当 $x \in \left(-\frac{1}{a}, 2\right)$ 时， $f'(x) > 0$ ，当 $x \in (2, +\infty)$ 时， $f'(x) < 0$ 。

$\therefore f(x)$ 在 $\left(-\infty, -\frac{1}{a}\right)$ ， $(2, +\infty)$ 递减，在 $\left(-\frac{1}{a}, 2\right)$ 递增，

注意到 $a \geq 1$ 时，函数 $g(x) = ax^2 + x - 1$ 在 $(2, +\infty)$ 单调递增，且 $g(2) = 4a + 1 > 0$ 

函数 $f(x)$ 的图象如下：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c97e8fe-b6da-4437-879f-e07d7d8172a1/fd66cc56494eb977b2b374fb6699a95ca7b13900866851ec4bd8beb551c9a736.jpg)


$\because a \geq 1, \therefore \frac{1}{a} \in (0,1]$ ，则 $f\left(-\frac{1}{a}\right) = -\mathrm{e}^{\frac{1}{a}} \geq -\mathrm{e}$ ，

$$
\therefore f (x) _ {\min} = - \mathrm{e} ^ {\frac {1}{a}} \geq - \mathrm{e}
$$

∴当 $a \geq 1$ 时， $f(x) + e \geq 0$ .

【点评】本题考查了导数的几何意义，及利用导数求单调性、最值，考查了数形结合思想，属于中档题.

【第18题】

(2016 新课标III) 设函数 $f(x)=\ln x-x+1$ .

(1) 讨论 $f(x)$ 的单调性;

（2）证明当 $x \in (1, +\infty)$ 时， $1 < \frac{x - 1}{\ln x} < x$ ；

（3）设 $c > 1$ ，证明当 $x\in (0,1)$ 时， $1 + (c - 1)x > c^x$ 

【分析】（1）求出导数，由导数大于0，可得增区间；导数小于0，可得减区间，注意函数的定义域；

（2）由题意可得即证 $\ln x < x - 1 < x\ln x$ 。运用（1）的单调性可得 $\ln x < x - 1$ ，设

$F(x)=x\ln x-x+1,\quad x>1$ ，求出单调性，即可得到 $x-1<x\ln x$ 成立；

（3）设 $G(x) = 1 + (c - 1)x - c^x$ ，求 $G(x)$ 的二次导数，判断 $G'(x)$ 的单调性，进而证明原不等式.

【解答】解：（1）函数 $f(x)=\ln x-x+1$ 的导数为 $f'(x)=\frac{1}{x}-1$ ，

由 $f'(x)>0$ ，可得 0<x<1；由 $f'(x)<0$ ，可得 x>1。

即有 $f(x)$ 的增区间为 $(0,1)$ ；减区间为 $(1, +\infty)$ ；

（2）证明：当 $x \in (1, +\infty)$ 时， $1 < \frac{x - 1}{\ln x} < x$ ，即为 $\ln x < x - 1 < x \ln x$ 。

由（1）可得 $f(x) = \ln x - x + 1$ 在 $(1, +\infty)$ 递减，

可得 $f(x) < f(1) = 0$ ，即有 $\ln x < x - 1$ 

设 $F(x) = x\ln x - x + 1$ ， $x > 1$ ， $F^{\prime}(x) = 1 + \ln x - 1 = \ln x$ 

当 x>1 时， $F'(x)>0$ ，可得 $F(x)$ 递增，即有 $F(x)>F(1)=0$ ，

即有 $x \ln x > x - 1$ ，则原不等式成立；

（3）证明：设 $G(x)=1+(c-1)x-c^{x}$ ,

则需要证明：当 $x \in (0,1)$ 时， $G(x) > 0$ （ $c > 1$ ）；

$$
G ^ {\prime} (x) = c - 1 - c ^ {x} \ln c, G ^ {\prime \prime} (x) = - (\ln c) ^ {2} c ^ {x} <   0,
$$

∴ $G'(x)$ 在 $(0,1)$ 单调递减，而 $G'(0)=c-1-\ln c$ ， $G'(1)=c-1-c\ln c$ ，

由（1）中 $f(x)$ 的单调性，可得 $G'(0)=c-1-\ln c>0$ ，由（2）可得

$$
G ^ {\prime} (1) = c - 1 - c \ln c = c (1 - \ln c) - 1 <   0,
$$

∴ $\exists t\in(0,1)$ ，使得 $G'(t)=0$ ，即 $x\in(0,t)$ 时， $G'(x)>0$ ， $x\in(t,1)$ 时， $G'(x)<0$ ；

即 $G(x)$ 在 $(0,t)$ 递增，在 $(t,1)$ 递减；

又因为： $G(0)=G(1)=0$ ，

∴ $x \in (0,1)$ 时 $G(x) > 0$ 成立，不等式得证；

即 c>1，当 $x\in(0,1)$ 时， $1+(c-1)x>c^{x}$ .

【点评】本题考查导数的运用：求单调区间和极值、最值，考查不等式的证明，注意运用构造函数法，求出导数判断单调性，考查推理和运算能力，属于中档题.

【第19题】

(2017•新课标III) 已知函数 $f(x)=\ln x+ax^{2}+(2a+1)x$ .

(1) 讨论 $f(x)$ 的单调性;

(2) 当 a<0 时，证明 $f(x)\leq-\frac{3}{4a}-2$ .

【分析】（1）题干求导可知 $f'(x) = \frac{(2ax + 1)(x + 1)}{x}$ （ $x > 0$ ），分 $a = 0, a > 0, a < 0$ 三种情况讨论 $f'(x)$ 与0的大小关系可得结论；

（2）通过（1）可知 $f(x)_{\max} = f\left(-\frac{1}{2a}\right) = -1 - \ln 2 - \frac{1}{4a} + \ln \left(-\frac{1}{a}\right)$ ，进而转化可知问题转化为证明：当 $t > 0$ 时 $-\frac{1}{2} t + \ln t \leq -1 + \ln 2$ 。进而令 $g(t) = -\frac{1}{2} t + \ln t$ ，利用导数求出 $y = g(t)$ 的最大值即可。

【解答】（1）解：因为 $f(x)=\ln x+ax^{2}+(2a+1)x$ 

求导 $f'(x)=\frac{1}{x}+2ax+(2a+1)=\frac{2ax^{2}+(2a+1)x+1}{x}=\frac{(2ax+1)(x+1)}{x}\quad(x>0)$ ,

①当 a=0 时， $f'(x)=\frac{1}{x}+1>0$ 恒成立，此时 $y=f(x)$ 在 $(0,+\infty)$ 上单调递增；

②当 $a > 0$ ，由于 $x > 0$ ，所以 $(2ax + 1)(x + 1) > 0$ 恒成立，此时 $y = f(x)$ 在 $(0, +\infty)$ 上单调递增；

③当 a<0 时，令 $f'(x)=0$ ，解得 $x=-\frac{1}{2a}$ .

因为当 $x \in \left(0, -\frac{1}{2a}\right)$ 时， $f'(x) > 0$ ；当 $x \in \left(-\frac{1}{2a}, +\infty\right)$ 时， $f'(x) < 0$ ；

所以 $y = f(x)$ 在 $\left(0, -\frac{1}{2a}\right)$ 上单调递增，在 $\left(-\frac{1}{2a}, +\infty\right)$ 上单调递减.

综上可知：当 $a \geq 0$ 时， $f(x)$ 在 $(0, +\infty)$ 上单调递增；

当 $a < 0$ 时， $f(x)$ 在 $\left(0, -\frac{1}{2a}\right)$ 上单调递增，在 $\left(-\frac{1}{2a}, +\infty\right)$ 上单调递减.

(2) 证明:

由（1）可知：当 $a < 0$ 时， $f(x)$ 在 $\left(0, -\frac{1}{2a}\right)$ 上单调递增，在 $\left(-\frac{1}{2a}, +\infty\right)$ 上单调递减，所以当 $x = -\frac{1}{2a}$ 时函数 $y = f(x)$ 取最大值 $f(x)_{\max} = f\left(-\frac{1}{2a}\right) = -1 - \ln 2 - \frac{1}{4a} + \ln \left(-\frac{1}{a}\right)$ . 从而要证 $f(x) \leq -\frac{3}{4a} - 2$ ，即证 $f\left(-\frac{1}{2a}\right) \leq -\frac{3}{4a} - 2$ ，

即证 $-1 - \ln 2 - \frac{1}{4a} +\ln \left(-\frac{1}{a}\right)\leq -\frac{3}{4a} -2$ ，即证 $-\frac{1}{2}\left(-\frac{1}{a}\right) + \ln \left(-\frac{1}{a}\right)\leq -1 + \ln 2.$ 

令 $t = -\frac{1}{a}$ ，则 $t > 0$ ，问题转化为证明： $-\frac{1}{2} t + \ln t \leq -1 + \ln 2$ 。（*）

令 $g(t) = -\frac{1}{2} t + \ln t$ ，则 $g'(t) = -\frac{1}{2} + \frac{1}{t}$ ，

令 $g'(t)=0$ 可知 t=2，则当 0<t<2 时 $g'(t)>0$ ；当 t>2 时 $g'(t)<0$ 。

所以 $y = g(t)$ 在 $(0,2)$ 上单调递增，在 $(2, +\infty)$ 上单调递减，

即 $g(t) \leq g(2) = -\frac{1}{2} \times 2 + \ln 2 = -1 + \ln 2$ ，即（*）式成立，

所以当 $a < 0$ 时， $f(x) \leq -\frac{3}{4a} - 2$ 成立.

【点评】本题考查利用导数研究函数的单调性，考查分类讨论的思想，考查转化能力，考查运算求解能力，注意解题方法的积累，属于中档题.

【第20题】

(2015 新课标 I) 设函数 $f(x)=\mathrm{e}^{2x}-a\ln x$ .

（1）讨论 $f(x)$ 的导函数 $f'(x)$ 零点的个数；

（2）证明：当 $a > 0$ 时， $f(x) \geq 2a + a\ln \frac{2}{a}$ .

【分析】（1）先求导，在分类讨论，当 $a \leq 0$ 时，当 $a > 0$ 时，根据零点存在定理，即可求出；

（2）设导函数 $f'(x)$ 在 $(0, +\infty)$ 上的唯一零点为 $x_0$ ，根据函数 $f(x)$ 的单调性得到函数的最小值 $f(x_0)$ ，只要最小值大于 $2a + a\ln \frac{2}{a}$ ，问题得以证明.

【解答】解：（1） $f(x)=\mathrm{e}^{2x}-a\ln x$ 的定义域为 $(0,+\infty)$ ，

$$
\therefore f ^ {\prime} (x) = 2 \mathrm{e} ^ {2 x} - \frac {a}{x}
$$

当 $a \leq 0$ 时， $f'(x) > 0$ 恒成立，故 $f'(x)$ 没有零点，

当 a > 0 时，∵ $y = e^{2x}$ 为单调递增， $y = -\frac{a}{x}$ 单调递增，

∴ $f'(x)$ 在 $(0, +\infty)$ 单调递增，

又 $f'(a)>0$ 

假设存在 b 满足 $0 < b < \ln \frac{a}{2}$ 时，且 $b < \frac{1}{4}$ ， $f'(b) < 0$ ，

故当 $a > 0$ 时，导函数 $f'(x)$ 存在唯一的零点；

（2）由（1）知，可设导函数 $f'(x)$ 在 $(0,+\infty)$ 上的唯一零点为 $x_{0}$ ，

当 $x \in (0, x_{0})$ 时， $f'(x) < 0$ ，

当 $x \in (x_{0}, +\infty)$ 时， $f'(x) > 0$ ，

故 $f(x)$ 在 $\left(0, x_0\right)$ 单调递减，在 $\left(x_0, +\infty\right)$ 单调递增，

所欲当 $x = x_0$ 时， $f(x)$ 取得最小值，最小值为 $f(x_0)$ ，

由于 $2e^{2x_{0}} - \frac{a}{x_{0}} = 0$ ，

所以 $f\left(x_0\right) = \frac{a}{2x_0} + 2ax_0 + a\ln \frac{2}{a} \geq 2a + a\ln \frac{2}{a}$ .

故当 $a > 0$ 时， $f(x) \geq 2a + a\ln \frac{2}{a}$ .

【点评】本题考查了导数和函数单调性的关系和最值的关系，以及函数的零点存在定理，属于中档题.

【题型五：不等式的证明-双变量】

【第21题】

(2018 秋·周口期末) 已知函数 $f(x)=ax^{2}-2\ln x$ ( $a \in R$ ).

（1）讨论函数 $f(x)$ 的单调性；

（2）当 $a = \frac{1}{\mathrm{e}^2}$ 时，若函数 $y = f(x)$ 的两个零点分别为 $x_{1}$ ， $x_{2}$ （ $x_{1} < x_{2}$ ），证明： $\ln (x_{1} + x_{2}) > \ln 2 + 1$ 。

【分析】（1）求函数的定义域和函数的导数，分 $a \leq 0$ 和 $a > 0$ 分类讨论函数的单调性即可；

（2）欲证 $\ln\left(x_{1}+x_{2}\right)>\ln2+1$ ，只需证 $x_{1}+x_{2}>2e$ ，即证 $x_{1}>2e-x_{2}$ ，只需证

$f(2\mathrm{e} - x_2) > f(x_1) = 0$ ，将 $f(2\mathrm{e} - x_2)$ 表示出来化简整理并构造函数

$g(t) = 4 - \frac{4t}{\mathrm{e}} + 2\ln t - 2\ln (2\mathrm{e} - 1)$ ，由函数 $g(t)$ 的单调性即可证明.

【解答】解：（1）易知 $f(x)$ 的定义域是 $(0, +\infty)$ ，

$$
f ^ {\prime} (x) = 2 a x - \frac {2}{x} = \frac {2 (a x ^ {2} - 1)}{x},
$$

当 $a \leq 0$ 时， $f'(x) < 0$ ， $f(x)$ 在 $(0, +\infty)$ 递减，

当 $a > 0$ 时，令 $f^{\prime}(x) > 0$ ，解得 $x > \sqrt{\frac{1}{a}}$ 

故 $f(x)$ 在 $\left(0, \sqrt{\frac{1}{a}}\right)$ 递减，在 $\left(\sqrt{\frac{1}{a}}, +\infty\right)$ 递增；

（2）证明：当 $a = \frac{1}{\mathrm{e}^2}$ 时， $f(x) = \frac{x^2}{\mathrm{e}^2} - 2\ln x$ 

由（1）知 $f(x)_{\min} = f(\mathbf{e}) = -1$ ，且 $x_{1}\in (0,\mathbf{e})$ ， $x_{2}\in (\mathbf{e}, + \infty)$ 

又由 $f(2\mathrm{e}) = 2 - 2\ln 2 > 0$ 知 $x_{2} < 2\mathrm{e}$ ，即 $x_{2} \in (\mathrm{e}, 2\mathrm{e})$ ，故 $2\mathrm{e} - x_{2} \in (0, \mathrm{e})$ ，

由 $f(x_{2}) = \frac{x_{2}^{2}}{\mathrm{e}^{2}} - 2\ln x_{2} = 0$ ，得 $x_{2}^{2} = 2\mathrm{e}^{2}\ln x_{2}$ 

故 $f(2\mathrm{e} - x_2) = \frac{(2\mathrm{e} - x_2)^2}{\mathrm{e}^2} - 2\ln (2\mathrm{e} - x_2) = 4 - \frac{4x_2}{\mathrm{e}} + 2\ln x_2 - 2\ln (2\mathrm{e} - x_2), x_2 \in (\mathrm{e}, 2\mathrm{e})$ 

$$
\text {令} g (t) = 4 - \frac {4 t}{\mathrm{e}} + 2 \ln t - 2 \ln (2 \mathrm{e} - t), t \in (\mathrm{e}, 2 \mathrm{e}),
$$

则 $g'(t)=\frac{4(e-t)^{2}}{et(2e-t)}>0$ 

故 $g(t)$ 在 $(\mathrm{e},2\mathrm{e})$ 递增，故 $g(t) > g(\mathrm{e}) = 0$ ，即 $f(2\mathrm{e} - x_2) > 0 = f(x_1)$ 

又 $f(x)$ 在 $(0, \mathrm{e})$ 上单调递减，故 $2\mathrm{e} - x_2 < x_1$ ，即 $\ln (x_1 + x_2) > \ln 2 + 1$ ：

【点评】本题考查了函数的单调性，极值问题，考查导数的应用以及分类讨论思想，转化思想考查不等式的证明，是一道综合题.

【第22题】

(2018•新课标1) 已知函数 $f(x)=\frac{1}{x}-x+a\ln x$ .

(1) 讨论 $f(x)$ 的单调性;

（2）若 $f(x)$ 存在两个极值点 $x_{1}$ ， $x_{2}$ ，证明： $\frac{f(x_1) - f(x_2)}{x_1 - x_2} < a - 2$ 。

【分析】（1）求出函数的定义域和导数，利用函数单调性和导数之间的关系进行求解即可.

（2）将不等式进行等价转化，构造新函数，研究函数的单调性和最值即可得到结论.

【解答】解：（1）函数的定义域为 $(0, +\infty)$ ，

函数的导数 $f'(x)=-\frac{1}{x^{2}}-1+\frac{a}{x}=-\frac{x^{2}-ax+1}{x^{2}}$ ,

设 $g(x) = x^2 - ax + 1$ 

当 $a \leq 0$ 时， $g(x) > 0$ 恒成立，即 $f'(x) < 0$ 恒成立，此时函数 $f(x)$ 在 $(0, +\infty)$ 上是减函数，

当 $a > 0$ 时，判别式 $\Delta = a^2 -4$ 

①当 $0 < a \leq 2$ 时， $\Delta \leq 0$ ，即 $g(x) \geq 0$ ，即 $f'(x) \leq 0$ 恒成立，此时函数 $f(x)$ 在 $(0, +\infty)$ 上是减函数，

②当 a > 2 时，x， $f'(x)$ ， $f(x)$ 的变化如下表：

<table><tr><td>x</td><td><eq>\left(0, \frac{a - \sqrt{a^2 - 4}}{2}\right)</eq></td><td><eq>\frac{a - \sqrt{a^2 - 4}}{2}</eq></td><td><eq>\left(\frac{a - \sqrt{a^2 - 4}}{2}, \frac{a + \sqrt{a^2 - 4}}{2}\right)</eq></td><td><eq>\frac{a + \sqrt{a^2 - 4}}{2}</eq></td><td><eq>\left(\frac{a + \sqrt{a^2 - 4}}{2}, +\infty\right)</eq></td></tr><tr><td>f&#x27;(x)</td><td>-</td><td>0</td><td>+</td><td>0</td><td>-</td></tr><tr><td>f(x)</td><td>递减</td><td></td><td>递增</td><td></td><td>递减</td></tr></table>

综上当 $a \leq 2$ 时， $f(x)$ 在 $(0, +\infty)$ 上是减函数，

当 $a > 2$ 时，在 $\left(0, \frac{a - \sqrt{a^2 - 4}}{2}\right)$ 和 $\left(\frac{a + \sqrt{a^2 - 4}}{2}, +\infty\right)$ 上是减函数，

则 $\left(\frac{a - \sqrt{a^2 - 4}}{2},\frac{a + \sqrt{a^2 - 4}}{2}\right)$ 上是增函数.

(2) 由 (1) 知 $a > 2$ , $0 < x_{1} < 1 < x_{2}$ , $x_{1}x_{2} = 1$ ,

则 $f(x_{1}) - f(x_{2}) = (x_{2} - x_{1})\left(1 + \frac{1}{x_{1}x_{2}}\right) + a(\ln x_{1} - \ln x_{2}) = 2(x_{2} - x_{1}) + a(\ln x_{1} - \ln x_{2})$ 

则 $\frac{f(x_1) - f(x_2)}{x_1 - x_2} = -2 + \frac{a(\ln x_1 - \ln x_2)}{x_1 - x_2}$ ，则问题转为证明 $\frac{\ln x_1 - \ln x_2}{x_1 - x_2} < 1$ 即可，

即证明 $\ln x_{1} - \ln x_{2} > x_{1} - x_{2}$ ，则 $\ln x_{1} - \ln \frac{1}{x_{1}} >x_{1} - \frac{1}{x_{1}}$ ，即 $\ln x_1 + \ln x_1 > x_1 - \frac{1}{x_1}$ 

即证 $2\ln x_{1} > x_{1} - \frac{1}{x_{1}}$ 在 $(0,1)$ 上恒成立，

设 $h(x) = 2\ln x - x + \frac{1}{x}$ （ $0 < x < 1$ ），其中 $h(1) = 0$ ，

求导得 $h^{\prime}(x) = \frac{2}{x} -1 - \frac{1}{x^{2}} = -\frac{x^{2} - 2x + 1}{x^{2}} = -\frac{(x - 1)^{2}}{x^{2}} < 0$ 

则 $h(x)$ 在 $(0,1)$ 上单调递减，

∴ $h(x) > h(1)$ ，即 $2\ln x - x + \frac{1}{x} > 0$ ，

故 $2\ln x > x - \frac{1}{x}$ 

则 $\frac{f(x_1) - f(x_2)}{x_1 - x_2} < a - 2$ 成立.

（2）另解：注意到 $f\left(\frac{1}{x}\right) = x - \frac{1}{x} - a\ln x = -f(x)$ ，即 $f(x) + f\left(\frac{1}{x}\right) = 0$ ，

由韦达定理得 $x_{1}x_{2}=1,\quad x_{1}+x_{2}=a>2$ ，得 $0<x_{1}<1<x_{2},\quad x_{1}=\frac{1}{x_{2}}$ 

可得 $f(x_{2}) + f\left(\frac{1}{x_{2}}\right) = 0$ ，即 $f(x_{1}) + f(x_{2}) = 0$ 

要证 $\frac{f(x_1) - f(x_2)}{x_1 - x_2} < a - 2$ ，只要证 $\frac{-f(x_2) - f(x_2)}{x_1 - x_2} < a - 2$ 

即证 $2a\ln x_{2} - ax_{2} + \frac{a}{x_{2}} < 0 (x_{2} > 1)$ ,

构造函数 $h(x)=2a\ln x-ax+\frac{a}{x}$ （x>1）， $h'(x)=\frac{-a(x-1)^{2}}{x^{2}}\leq0$ 

∴ $h(x)$ 在 $(1, +\infty)$ 上单调递减，

$$
\therefore h (x) <   h (1) = 0,
$$

∴ $2a \ln x - ax + \frac{a}{x} < 0$ 成立，即 $2a \ln x_{2} - ax_{2} + \frac{a}{x_{2}} < 0 (x_{2} > 1)$ 成立.

即 $\frac{f(x_1) - f(x_2)}{x_1 - x_2} < a - 2$ 成立.

【点评】本题主要考查函数的单调性的判断，以及函数与不等式的综合，求函数的导数，利用导数的应用是解决本题的关键．综合性较强，难度较大.

【第23题】

(2019·江苏一模) 已知函数 $f(x)=\frac{a}{x}+\ln x$ （ $a\in R$ ）.

(1) 讨论 $f(x)$ 的单调性;

（2）设 $f(x)$ 的导函数为 $f'(x)$ ，若 $f(x)$ 有两个不相同的零点 $x_{1}$ ， $x_{2}$ .

①求实数 $a$ 的取值范围；

②证明： $x_{1}f^{\prime}(x_{1})+x_{2}f^{\prime}(x_{2})>2\ln a+2$ 

【分析】（1）求出函数的导数，通过讨论 a 的范围，求出函数的单调区间即可；

（2）①通过讨论 $a$ 的范围，求出函数的单调区间，结合函数的零点个数确定 $a$ 的范围即

可；②问题转化为证 $f\left(\frac{a^2}{x_2}\right) > f(x_1)$ ，即证 $f\left(\frac{a^2}{x_2}\right) > f(x_2)$ ，设函数

$F(x) = f\left(\frac{a^2}{x}\right) - f(x) = \frac{x}{a} -\frac{a}{x} -2\ln x + 2\ln a (x > a)$ ，根据函数的单调性证明即可.

【解答】解：（1） $f(x)$ 的定义域为 $(0, +\infty)$ ，且 $f'(x) = \frac{x - a}{x^2}$ .

(i) 当 $a \leq 0$ 时， $f'(x) > 0$ 成立，所以 $f(x)$ 在 $(0, +\infty)$ 为增函数；

(ii) 当 a > 0 时，

①当 x > a 时， $f'(x) > 0$ ，所以 $f(x)$ 在 $(a, +\infty)$ 上为增函数；

②当 0 < x < a 时， $f'(x) < 0$ ，所以 $f(x)$ 在 $(0, a)$ 上为减函数.

(2) ①由 (1) 知, 当 $a \leq 0$ 时, $f(x)$ 至多一个零点, 不合题意;

当 $a > 0$ 时， $f(x)$ 的最小值为 $f(a)$ ，

依题意知 $f(a)=1+\ln a<0$ ，解得 $0<a<\frac{1}{e}$ 

一方面，由于 $1 > a$ ， $f(1) = a > 0$ ， $f(x)$ 在 $(a, +\infty)$ 为增函数，且函数 $f(x)$ 的图象在

$(a,1)$ 上不间断.

所以 $f(x)$ 在 $(a, +\infty)$ 上有唯一的一个零点.

另一方面，因为 $0 < a < \frac{1}{e}$ ，所以 $0 < a^{2} < a < \frac{1}{e}$ ，

$f(a^{2})=\frac{1}{a}+\ln a^{2}=\frac{1}{a}+2\ln a$ ，令 $g(a)=\frac{1}{a}+2\ln a$ ，

当 $0 < a < \frac{1}{\mathrm{e}}$ 时， $g'(a) = -\frac{1}{a^2} + \frac{2}{a} = \frac{2a - 1}{a^2} < 0$ 

所以 $f(a^{2})=g(a)=\frac{1}{a}+2\ln a>g\left(\frac{1}{e}\right)=e-2>0$ 

又 $f(a) < 0$ ， $f(x)$ 在 $(0, a)$ 为减函数，且函数 $f(x)$ 的图象在 $\left(a^2, a\right)$ 上不间断.

所以 $f(x)$ 在 $(0, a)$ 有唯一的一个零点.

综上，实数 $a$ 的取值范围是 $\left(0, \frac{1}{\mathrm{e}}\right)$ .

②证明：设 $p = x_{1}f^{\prime}\left(x_{1}\right) + x_{2}f^{\prime}\left(x_{2}\right) = 1 - \frac{a}{x_{1}} +1 - \frac{a}{x_{2}} = 2 - \left(\frac{a}{x_1} +\frac{a}{x_2}\right).$ 

又 $\left\{ \begin{array}{l} \ln x_{1} + \frac{a}{x_{1}} = 0 \\ \ln x_{2} + \frac{a}{x_{2}} = 0 \end{array} \right.$ ，则 $p = 2 + \ln (x_{1}x_{2})$ 。

下面证明 $x_{1}x_{2}>a^{2}$ .

不妨设 $x_{1} < x_{2}$ ，由①知 $0 < x_{1} < a < x_{2}$ 。

要证 $x_{1}x_{2} > a^{2}$ ，即证 $x_{1} > \frac{a^{2}}{x_{2}}$ 

因为 $x_{1}$ ， $\frac{a^{2}}{x_{2}}\in(0,a)$ ， $f(x)$ 在 $(0,a)$ 上为减函数，

所以只要证 $f\left(\frac{a^2}{x_2}\right) > f(x_1)$ .

又 $f(x_{1}) = f(x_{2}) = 0$ ，即证 $f\left(\frac{a^2}{x_2}\right) > f(x_2)$ 

设函数 $F(x) = f\left(\frac{a^2}{x}\right) - f(x) = \frac{x}{a} - \frac{a}{x} - 2\ln x + 2\ln a (x > a)$ .

所以 $F^{\prime}(x) = \frac{(x - a)^{2}}{ax^{2}} >0$ ，所以 $F(x)$ 在 $(a, + \infty)$ 为增函数.

所以 $F\left(x_{2}\right) > F(a) = 0$ ，所以 $f\left(\frac{a^2}{x_2}\right) > f\left(x_2\right)$ 成立.

从而 $x_{1}x_{2} > a^{2}$ 成立.

所以 $p=2+\ln\left(x_{1}x_{2}\right)>2\ln a+2$ 

即 $x_{1}f'(x_{1}) + x_{2}f'(x_{2}) > 2\ln a + 2$ 成立.

【点评】本题考查了函数的单调性，最值问题，考查导数的应用以及分类讨论思想，转化思想，是一道综合题.

【第24题】

(2015·天津) 已知函数 $f(x)=nx-x^{n}$ ， $x\in R$ ，其中 $n\in N^{*}$ ，且 $n\geq2$ 。

(1) 讨论 $f(x)$ 的单调性;

（2）设曲线 $y = f(x)$ 与 $x$ 轴正半轴的交点为 $P$ ，曲线在点 $P$ 处的切线方程为 $y = g(x)$ ，求证：对于任意的正实数 $x$ ，都有 $f(x) \leq g(x)$ ；

（3）若关于 x 的方程 $f(x)=a$ （a 为实数）有两个正实数根 $x_{1}$ ， $x_{2}$ ，求证：

$$
\left| x _ {2} - x _ {1} \right| <   \frac {a}{1 - n} + 2
$$

【分析】（1）由 $f(x)=nx-x^{n}$ ，可得 $f'(x)$ ，分 n 为奇数和偶数两种情况利用导数即可得函数的单调性.

（2）设点 $P$ 的坐标为 $\left(x_0, 0\right)$ ，则可求 $x_0 = n^{\frac{1}{n-1}}$ ， $f'(x_0) = n - n^2$ ，可求

$g(x) = f'(x_0)(x - x_0)$ ， $F'(x) = f'(x) - f'(x_0)$ 。由 $f'(x) = -nx^{n-1} + n$ 在 $(0, +\infty)$ 上单调递减，可求 $F(x)$ 在 $(0, x_0)$ 内单调递增，在 $(x_0, +\infty)$ 上单调递减，即可得证。

（3）设 $x_{1} \leq x_{2}$ ，设方程 $g(x) = a$ 的根为 $x_{2}^{\prime}$ ，由（2）可得 $x_{2} \leq x_{2}^{\prime}$ 。设曲线 $y = f(x)$ 在原点处的切线方程为 $y = h(x)$ ，可得 $h(x) = nx$ ，设方程 $h(x) = a$ 的根为 $x_{1}^{\prime}$ ，可得 $x_{1}^{\prime} < x_{1}$ ，从而可得： $x_{2} - x_{1} < x_{2}^{\prime} - x_{1}^{\prime} = \frac{a}{1 - n} + x_{0}$ ，由 $n \geq 2$ ，即 $2^{n-1} = (1 + 1)^{n-1} \geq 1 + C_{n-1}^{1} = 1 + n - 1 = n$ ，推得： $2 \geq n^{\frac{1}{n-1}} = x_{0}$ ，即可得证。

【解答】

解：（1）由 $f(x)=nx-x^{n}$ ，可得 $f'(x)=n-nx^{n-1}=n(1-x^{n-1})$ ，其中 $n\in N^{*}$ ，且 $n\geq2$ 。

下面分两种情况讨论：

当 $n$ 为奇数时，

令 $f'(x)>0$ ，解得 -1<x<1 ；令 $f'(x)<0$ ，解得 x<-1 或 x>1 .

所以， $f(x)$ 在 $(- \infty, -1)$ ， $(1, +\infty)$ 上单调递减，在 $(-1, 1)$ 单调递增.

当 $n$ 为偶数时，

令 $f'(x)>0$ ，解得 x<1 ；令 $f'(x)<0$ ，解得 x>1 。

所以， $f(x)$ 在 $(-\infty ,1)$ 单调递增，在 $(1, + \infty)$ 上单调递减；

（2）证明：设点 P 的坐标为 $(x_{0}, 0)$ ，则 $x_{0} = n^{\frac{1}{n-1}}$ ， $f'(x_{0}) = n - n^{2}$ ，

曲线 $y = f(x)$ 在点 P 处的切线方程为 $y = f'(x_0)(x - x_0)$ ，即 $g(x) = f'(x_0)(x - x_0)$ ，

令 $F(x) = f(x) - g(x)$ ，即 $F(x) = f(x) - f'(x_0)(x - x_0)$ ，则 $F'(x) = f'(x) - f'(x_0)$ .

由于 $f^{\prime}(x) = -nx^{n - 1} + n$ 在 $(0, + \infty)$ 上单调递减，故 $F^{\prime}(x)$ 在 $(0, + \infty)$ 上单调递减，

又因为 $F'(x_{0})=0$ ，所以当 $x\in(0,x_{0})$ 时， $F'(x)>0$ ，当 $x\in(x_{0},+\infty)$ 时， $F'(x)<0$ ，

所以 $F(x)$ 在 $(0, x_0)$ 内单调递增，在 $(x_0, +\infty)$ 上单调递减，

所以对应任意的正实数 x，都有 $F(x) \leq F(x_{0}) = 0$ ，

即对于任意的正实数 x，都有 $f(x) \leq g(x)$ .

（3）证明：不妨设 $x_{1} \leq x_{2}$ ，

由（2）知 $g(x)=(n-n^{2})(x-x_{0})$ ,

设方程 $g(x)=a$ 的根为 $x_{2}^{\prime}$ ，可得 $x_{2}^{\prime}=\frac{a}{n-n^{2}}+x_{0}$ ，

由（2）知 $g(x_{2}) \geq f(x_{2}) = a = g(x_{2}^{\prime})$ ，可得 $x_{2} \leq x_{2}^{\prime}$ .

类似地，设曲线 $y = f(x)$ 在原点处的切线方程为 $y = h(x)$ ,

可得 $h(x) = nx$ ，当 $x\in (0, + \infty)$ ， $f(x) - h(x) = -x^n < 0$ 

即对于任意的 $x \in (0, +\infty)$ ， $f(x) < h(x)$ ，

设方程 $h(x)=a$ 的根为 $x_{1}^{\prime}$ ，可得 $x_{1}^{\prime}=\frac{a}{n}$ ，

因为 $h(x)=nx$ 在 $(-∞,+∞)$ 上单调递增，且 $h(x_{1}^{\prime})=a=f(x_{1})<h(x_{1})$ ,

因此 $x_{1}^{\prime} <   x_{1}$ ，

由此可得： $x_{2} - x_{1} <   x_{2}^{\prime} - x_{1}^{\prime} = \frac{a}{1 - n} +x_{0},$ 

因为 $n \geq 2$ ，所以 $2^{n-1} = (1 + 1)^{n-1} \geq 1 + C_{n-1}^1 = 1 + n - 1 = n$ ，

故： $2 \geq n^{\frac{1}{n-1}} = x_{0}$ .

所以： $\left|x_{2}-x_{1}\right|<\frac{a}{1-n}+2$ 

【点评】本题主要考查导数的运算、导数的几何意义、利用导数研究函数的性质、证明不等式等基础知识和方法，考查分类讨论思想、函数思想和化归思想，考查综合分析问题和解决问题的能力.

【第25题】

(2019·福州一模) 已知函数 $f(x)=a\ln x-x-\frac{a+1}{x}$ ( $a\in R$ ).

（1）求函数 $f(x)$ 的单调区间；

（2）当 $\mathbf{e} < a < 2\sqrt{\mathbf{e}}$ 时，关于 $x$ 的方程 $f(ax) = -\frac{a + 1}{ax}$ 有两个不同的实数解 $x_{1}, x_{2}$ ，求证： $x_{1} + x_{2} < 4x_{1}x_{2}$ .

【分析】（1）求出函数的导数，通过讨论 $a$ 的范围求出函数的单调区间即可；

（2）求出函数的导数，通过讨论 $a$ 的范围求出函数的单调区间，结合函数的单调性证明即可.

【解答】解：函数 $f(x)$ 的定义域是 $(0, +\infty)$ ,

$$
f ^ {\prime} (x) = \frac {a}{x} - 1 - \frac {1 + a}{x ^ {2}} = \frac {- x ^ {2} + a x + 1 + a}{x ^ {2}} = \frac {- (x + 1) [ x - (1 + a) ]}{x ^ {2}},
$$

①当 $a + 1 > 0$ ，即 $a > -1$ 时， $f(x)$ 在 $(0,1 + a)$ 递减，在 $(1 + a, +\infty)$ 递增，

②当 $a+1 \leq 0$ ，即 $a \leq -1$ 时， $f(x)$ 在 $(0, +\infty)$ 递增.

（2）证明：设 $g(x)=f(ax)+\frac{a+1}{ax}=a(\ln a+\ln x-x)$ ,

所以 $g'(x)=\frac{a(1-x)}{x}$ （x>0），

当 0 < x < 1 时， $g'(x) > 0$ ，函数 $g(x)$ 在区间 $(0,1)$ 上单调递增；

当 x>1 时， $g'(x)<0$ ，函数 $g(x)$ 在区间 $(1,+\infty)$ 上单调递减；

所以 $g(x)$ 在 x=1 处取得最大值.

当 $\mathbf{e} < a < 2\sqrt{\mathbf{e}}$ 时，方程 $f(ax) = -\frac{a + 1}{ax}$ 有两个不同的实数解 $x_{1}, x_{2}$ ，

所以函数 $g(x)$ 的两个不同的零点 $x_{1}$ ， $x_{2}$ ，一个零点比 1 小，一个零点比 1 大.

不妨设 $0 < x_{1} < 1 < x_{2}$ ,

由 $g(x_{1})=0$ ，且 $g(x_{2})=0$ ，得 $x_{1}=\ln(ax_{1})$ ，且 $x_{2}=\ln(ax_{2})$ ，

则 $x_{1} = \frac{1}{a}\mathrm{e}^{x_{1}}$ ， $x_{2} = \frac{1}{a}\mathrm{e}^{x_{2}}$ ，所以 $x_{1}x_{2} = \frac{1}{a^{2}}\mathrm{e}^{x_{1} + x_{2}}$ 

所以 $\frac{x_1x_2}{x_1 + x_2} = \frac{1}{a^2}\cdot \frac{\mathrm{e}^{x_1 + x_2}}{x_1 + x_2}$ ，令 $x_{1} + x_{2} = t$ ， $h(t) = \frac{\mathrm{e}^{t}}{t}$ ， $h^{\prime}(t) = \frac{\mathrm{e}^{t}\cdot t - \mathrm{e}^{t}}{t^{2}} = \frac{\mathrm{e}^{t}(t - 1)}{t^{2}}.$ 

$\because t=x_{1}+x_{2},\quad0<x_{1}<1<x_{2},\quad\therefore t>1,$ 所以 $h'(t)>0,$ 

所以函数 $h(t)$ 在区间 $(1, +\infty)$ 上单调递增， $h(t) > h(1) = e$ 

所以 $\frac{x_1x_2}{x_1 + x_2} = \frac{1}{a^2}\frac{\mathrm{e}^{x_1 + x_2}}{x_1 + x_2} >\frac{\mathrm{e}}{a^2} >\frac{\mathrm{e}}{4\mathrm{e}} = \frac{1}{4},$ 

又因为 $x_{1} + x_{2} > 1$ ，所以 $x_{1} + x_{2} < 4x_{1}x_{2}$ 

【点评】本题考查了函数的单调性，最值问题，考查导数的应用以及分类讨论思想，转化思想，是一道综合题.

【题型六：零点个数的判定】

【第26题】

(2019•大庆二模) 已知函数 $f(x)=x^{2}-2a\ln x$ ( $a\in R$ ).

（1）当 $a = \frac{1}{2}$ 时，点 $M$ 在函数 $y = f(x)$ 的图象上运动，直线 $y = x - 2$ 与函数 $y = f(x)$ 的图象不相交，求点 $M$ 到直线 $y = x - 2$ 距离的最小值；

(2) 讨论函数 $f(x)$ 零点的个数，并说明理由.

【分析】（1）首先写出函数的定义域，对函数求导，分析在什么情况下满足距离最小，构造等量关系式，求解，得到对应的点的坐标，之后应用点到直线的距离公式进行求解即可；

（2）对函数求导，分情况讨论函数的单调性，依次得出函数零点的个数.

【解答】解：（1） $f(x)$ 的定义域为 $(0, +\infty)$ ,

$a=\frac{1}{2}$ 时， $f(x)=x^{2}-\ln x,\quad f'(x)=2x-\frac{1}{x},$ 

令 $f'(x)=1$ ，解得：x=1 或 $x=-\frac{1}{2}$ ，

又 $f(1) = 1$ ，故图像上的点到直线 $x - y - 2 = 0$ 的距离的最小值即为点 $M(1,1)$ 到直线

$x - y - 2 = 0$ 的距离，其距离 $d = \frac{|1 - 1 - 2|}{\sqrt{2}} = \sqrt{2}$ 

（2）由 $f(x)=0$ ，得 $2a=\frac{x^{2}}{\ln x}$ （x>0 且 $x\neq1$ ），

设 $g(x)=\frac{x^{2}}{\ln x}$ （x>0 且 $x\neq1$ ），y=2a，

问题转化为讨论 $y = g(x)$ 的图象和 $y = 2a$ 的图象的交点个数问题，

$g'(x)=\frac{x(2\ln x-1)}{\ln^{2}x},\quad(x>0 \text{ 且 } x\neq1),$ 

令 $g'(x)=0$ ，解得 $x=\sqrt{e}$ 

当 0 < x < 1 或 $1 < x < \sqrt{e}$ 时， $g'(x) < 0$ ，当 $x > \sqrt{e}$ 时， $g'(x) > 0$ ，

故 $g(x)$ 在 $(0,1)$ ， $\left(1, \sqrt{\mathrm{e}}\right)$ 递减，在 $\left(\sqrt{\mathrm{e}}, +\infty\right)$ 递增，

故 $g(x)_{\text{极小值}} = g(\sqrt{\mathrm{e}}) = 2\mathrm{e}$ 

又 $0 < x < 1$ 时， $g(x) < 0$ ，当 $x > 1$ 时， $g(x) > 0$ ，故当 $2a < 0$ 或 $2a = 2\mathrm{e}$ 即 $a < 0$ 或 $a = \mathrm{e}$ 时，直线 $y = 2a$ 与函数 $y = g(x)$ 的图象有1个交点，当 $2a > 2\mathrm{e}$ 即 $a > \mathrm{e}$ 时，有2个交点，

当 $0 \leq a < e$ 时没有交点，

故函数 $f(x)$ 当 $a < 0$ 或 $a = e$ 时1个零点，

【点评】该题考查的是有关应用导数研究函数的问题，涉及到的知识点有图象上的点到直线的距离的最小值的求解，导数的几何意义，应用导数研究函数的零点的问题，注意对分类讨论思想的应用，要做到不重不漏，属于较难题目.

当 a<0 或 a=e 时 2 个零点， $0 \leq a < e$ 时没有零点.

【第27题】

(2018 秋·菏泽期末) 已知函数 $f(x)=\ln x+\frac{a}{x}-1,\quad a\in\mathbf{R}$ .

（1）当 $a > 0$ 时，若函数 $f(x)$ 在区间[1,3]上的最小值为 $\frac{1}{3}$ ，求 $a$ 的值；

(2) 讨论函数 $g(x)=f'(x)-\frac{x}{3}$ 零点的个数.

【分析】（1）首先求解导函数，然后分类讨论求解实数 $a$ 的值即可；

（2）首先求解导函数，然后进行二次求导，结合二阶导函数的解析式讨论函数的零点个数即可.

【解答】解：（1） $f'(x)=\frac{1}{x}-\frac{a}{x^{2}}=\frac{x-a}{x^{2}},x>0,$ 

当 $0 < a \leq 1$ 时， $f'(x) > 0$ 在 $(1,3)$ 上恒成立，这时 $f(x)$ 在 $[1,3]$ 上为增函数，

∴ $f(x)_{\min}=f(1)=a-1$ ，令 $a-1=\frac{1}{3}$ 得 $a=\frac{4}{3}>1$ （舍去），

当 1 < a < 3 时，由 $f'(x) = 0$ 得， $x = a \in (1, 3)$ ，

若 $x \in (1, a)$ ，有 $f'(x) < 0$ ， $f(x)$ 在求 $[1, a]$ 上为减函数，

若 $x \in (a,3)$ ，有 $f'(x) > 0$ ， $f(x)$ 在 $[a,3]$ 上为增函数，

∴ $f(x)_{\min} = f(a) = \ln a$ ，令 $\ln a = \frac{1}{3}$ ，得 $a = e^{\frac{1}{3}}$ .

当 $a \geq 3$ 时， $f'(x) < 0$ 在 $(1,3)$ 上恒成立，这时 $f(x)$ 在 $[1,3]$ 上为减函数，

∴ $f(x)_{\min} = f(3) = \ln 3 + \frac{a}{3} - 1$ ，令 $\ln 3 + \frac{a}{3} - 1 = \frac{1}{3}$ 得 $a = 4 - 3 \ln 3 < 2$ （舍去）.

综上可知， $a = \mathrm{e}^{\frac{1}{3}}$ 

(2) $\because$ 函数 $g(x) = f'(x) - \frac{x}{3} = \frac{1}{x} - \frac{a}{x^2} - \frac{x}{3}$ , $x > 0$ ,

令 $g(x) = 0$ ，得 $a = -\frac{1}{3} x^3 +x$ ， $x > 0$ 

设 $\varphi(x) = -\frac{1}{3} x^3 + x, \quad x \geq 0, \quad \varphi'(x) = -(x - 1)(x + 1)$ ,

当 $x \in (0,1)$ 时， $\varphi'(x) > 0$ ，此时 $\varphi(x)$ 在 $(0,1)$ 上单调递增，

当 $x \in (1, +\infty)$ 时， $\varphi'(x) < 0$ ，此时 $\varphi(x)$ 在 $(1, +\infty)$ 上单调递减，

所以 $x = 1$ 是 $\varphi (x)$ 的唯一极值点，且是极大值点，因此 $x = 1$ 也是 $\varphi (x)$ 的最大值点，

$\varphi(x)$ 的最大值为 $\varphi(x)=\frac{2}{3}$ .

又 $\varphi(0) = 0$ ，结合 $\varphi(0) = 0$ 的图象可知：

② 当 $a > \frac{2}{3}$ 时，函数 $g(x)$ 无零点；

②当 $a=\frac{2}{3}$ 时，函数 $g(x)$ 有且仅有一个零点；

③当 $0 < a < \frac{2}{3}$ 时，函数 $g(x)$ 有两个零点；

③ $a \leq 0$ 时，函数 $g(x)$ 有且只有一个零点；

综上所述，当 $a > \frac{2}{3}$ 时，函数 $g(x)$ 无零点；当 $a = \frac{2}{3}$ 或 $a \leq 0$ 时，函数 $g(x)$ 有且仅有一个零点；

当 $0 < a < \frac{2}{3}$ 时，函数 $g(x)$ 有两个零点.

【点评】点睛：本题主要考查导数研究函数的单调性，导数研究函数的零点个数，分类讨论的数学思想等知识，属于中等题.

【第28题】

(2018 秋•内江期末) 已知函数 $f(x) = \ln x + mx$ （其中 $0 < m < e$ ， $e = 2.71828 \cdots \cdots$ 为自然对数的底数）.

（1）试判断函数 $f(x)$ 的单调性，并予以说明；

(2) 试确定函数 $f(x)$ 的零点个数.

【分析】（1）利用定义证明即可；

（2）需要分类讨论，当 $0 < m < \mathrm{e}$ 时，根据函数零点定理，以及函数的单调性，根据根据函数零点定理得到结论.

【解答】解：（1）因为函数 $f(x)$ 的定义域为 $(0, +\infty)$ ，设 $0 < x_{1} < x_{2}$ ，

所以 $f(x)_{1}=\ln x_{1}+mx_{1}$ ， $f(x)_{2}=\ln x_{2}+mx_{2}$ ，

所以 $f(x_{1}) - f(x_{2}) = \ln x_{1} - \ln x_{2} + m(x_{1} - x_{2}) = \ln \frac{x_{1}}{x_{2}} +m(x_{1} - x_{2}),$ 

因为 $0 < x_{1} < x_{2}$ ，m > 0，所以 $\frac{x_{1}}{x_{2}} < 1$ ，所以 $\ln \frac{x_{1}}{x_{2}} + m(x_{1} - x_{2}) < 0$ ，

所以 $f(x_{1})-f(x_{2})<0$ ，即 $f(x_{1})<f(x_{2})$ 

所以 $f(x)$ 在定义域上单调递增.

(2) 函数 $f(x)$ 的零点只有一个.

当 $0 < m < \mathrm{e}$ 时， $f(1) = \ln 1 + m = m > 0$ 

$$
f \left(\frac {1}{\mathrm{e}}\right) = \ln \frac {1}{\mathrm{e}} + m \times \frac {1}{\mathrm{e}} = - 1 + \frac {m}{\mathrm{e}} = \frac {m - \mathrm{e}}{\mathrm{e}} <   0,
$$

且函数 $f(x)$ 在 $\left[\frac{1}{\mathrm{e}}, 1\right]$ 上的图象是连续不间断曲线，

所以由零点定理可得函数 $f(x)$ 在 $\left[\frac{1}{\mathrm{e}}, 1\right]$ 上存在一个零点，

又由（1）得 $f(x)$ 在定义域上单调递增，所以函数 $f(x)$ 的零点只有一个.

【点评】本题考查了函数零点存在定理和函数的单调性，培养可分类讨论的能力，转化能力，运算能力，属于中档题.

【第29题】

(2019·乌鲁木齐一模) 已知函数 $f(x)=x\ln x+ax^{2}$ .

（1）若 $y=f(x)$ 的图象在点 x=1 处的切线与直线 $x+y=0$ 平行，求 a 的值；

(2) 若 $a \geq 0$ ，讨论 $f(x)$ 的零点个数.

【分析】（1）求得 $f(x)$ 的导数，可得切线的斜率，由两直线平行的条件：斜率相等，可得a的值；

（2）讨论 a=0 ，由 $f(x)=0$ ，可得 x=1 ；a>0 时，由 $f(x)=0$ ，可得 $-a=\frac{\ln x}{x}$ 

$x > 0$ ，设 $g(x) = \frac{\ln x}{x}$ ，求得导数和单调性、极值和最值，画出图象，即可得到所求零点个数.

【解答】解：（1）函数 $f(x) = x\ln x + ax^2$ ，

导数为 $f'(x)=1+\ln x+2ax,\quad x>0$ 

图象在点 x=1 处的切线斜率为 $1+2a$ ，

由切线与直线 $x + y = 0$ 平行，可得 $1 + 2a = -1$ ，

解得 $a = -1$ 

（2）若 a=0 ，可得 $f(x)=x\ln x$ 

由 $f(x) = 0$ ，可得 $x = 1$ （0舍去），即 $f(x)$ 的零点个数为1；

若 $a > 0$ ，由 $f(x) = 0$ ，即为 $\ln x + ax = 0$ 

可得 $-a=\frac{\ln x}{x}$ ，x>0，

设 $g(x) = \frac{\ln x}{x}$ , $g'(x) = \frac{1 - \ln x}{x^2}$ ,

当 $x > \mathrm{e}$ 时， $g'(x) < 0$ ， $g(x)$ 递减；当 $0 < x < \mathrm{e}$ 时， $g'(x) > 0$ ， $g(x)$ 递增，

可得 $x = \mathrm{e}$ 处 $g(x)$ 取得极大值，且为最大值 $\frac{1}{\mathrm{e}}$ 

$g(x)$ 的图象如下图：

由 a > 0，即 -a < 0，可得 y = -a 和 $y = g(x)$ 的图象只有一个交点，

即 $a > 0$ 时， $f(x)$ 的零点个数为1，

综上可得 $f(x)$ 在 $a \geq 0$ 的零点个数为1.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c97e8fe-b6da-4437-879f-e07d7d8172a1/55e205746a064ebd98ce9c828ce60ddcee1a4cd3de3be5de38d8eae0167f3f6d.jpg)


【点评】本题考查函数的导数的运用：求切线方程和单调性、极值和最值，考查函数的零点个数问题，注意运用分类讨论思想方法和数形结合思想，考查运算能力，属于中档题.

【第30题】

(2019·周至县一模) 设函数 $f(x)=x^{2}-a\ln x(a\neq0)$ .

（1）讨论函数 $f(x)$ 的单调性

（2）若 $a = 2$ ， $g(x) = x - 2\sqrt{x}$ ，求证：函数 $h(x) = f(x) - g(x) - 2$ 在 $(0, + \infty)$ 上有唯一零点.

【分析】（1）求出函数的导数，通过讨论 $a$ 的范围，求出函数的单调区间即可；

(2) 求出 $h(x)$ 的导数，得到函数的单调性，判断即可.

【解答】解：（1） $f'(x)=2x-\frac{a}{x}=\frac{2x^{2}-a}{x}$ ，

① $a \leq 0$ ， $f'(x) \geq 0$ 即 $f(x)$ 在 $(0, +\infty)$ 递增，

② a > 0，令 $f'(x) = 0$ ，解得： $x = \sqrt{\frac{a}{2}}$ ，

故 $f(x)$ 在 $\left(0, \sqrt{\frac{a}{2}}\right)$ 递减，在 $\left(\sqrt{\frac{a}{2}}, +\infty\right)$ 递增；

（2）证明：由已知得 $h(x) = x^{2} - 2\ln x - x + 2\sqrt{x} - 2$ ， $h(1) = 0$ 

$h^{\prime}(x) = 2x - \frac{2}{x} -1 + \frac{1}{\sqrt{x}} = \frac{(\sqrt{x} - 1)\left[2(x + 1)(\sqrt{x} + 1) - \sqrt{x}\right]}{x},$ 

$$
\because 2 (x + 1) (\sqrt {x} + 1) - \sqrt {x} > 0,
$$

∴ $h(x)$ 在 $(0,1)$ 递减，在 $(1,+\infty)$ 递增，

故 $h(x)$ 在 $(0,+\infty)$ 上有唯一零点.

【点评】本题考查了函数的单调性问题，考查导数的应用以及函数的零点问题，是一道中档题.

【题型七：已知零点个数求参】

【第31题】

(2018 秋·咸阳期末) 已知函数 $f(x)=\frac{1}{2}x^{2}-a^{2}\ln x$ (a>0).

(1) 讨论 $f(x)$ 的单调性;

(2) 若 $f(x)$ 在 $[1, e]$ 上没有零点，求 a 的取值范围.

【分析】（1）求出 $f'(x)$ ，解不等式 $f'(x)>0$ ， $f'(x)<0$ ，即可求出 $f(x)$ 的单调区间；

（2）用导数求出函数 $f(x)$ 在区间 $[1, e]$ 上没有零点，只需在 $[1, e]$ 上 $f(x)_{\min} > 0$ 或

$f(x)_{\max} < 0$ ，分类讨论，根据导数和函数的最值得关系即可求出.

【解答】解：（1） $f'(x)=x-\frac{a^{2}}{x}=\frac{x^{2}-a^{2}}{x}\quad(x>0)$ ,

令 $f'(x) > 0$ ，解得 $x > a$ ；令 $f'(x) < 0$ ，解得 $0 < x < a$ ，

∴函数 $f(x)$ 的单调增区间为 $(a, +\infty)$ ，单调减区间为 $(0, a)$ .

（2）要使 $f(x)$ 在 $[1,e]$ 上没有零点，只需在 $[1,e]$ 上 $f(x)_{\min}>0$ 或 $f(x)_{\max}<0$ 

又 $f(1) = \frac{1}{2} > 0$ ，只需在区间 $[1, e]$ 上， $f(x)_{\min} > 0$ .

①当 $a \geq e$ 时， $f(x)$ 在区间 $[1, e]$ 上单调递减，则 $f(x)_{\min} = f(e) = \frac{1}{2} e^2 - a^2 > 0$ 

解得 $0 < a < \frac{\sqrt{2}}{2}\mathrm{e}$ 与 $a \geq \mathrm{e}$ 矛盾.

②当 $1 < a < \mathrm{e}$ 时， $f(x)$ 在区间 $[1, a)$ 上单调递减，在区间 $(a, \mathrm{e}]$ 上单调递增，

$f(x)_{\min}=f(a)=\frac{1}{2}a^{2}(1-2\ln a)>0$ ，解得 $0<a<\sqrt{e}$ ，∴ $1<a<\sqrt{e}$ ，

③当 $0 < a \leq 1$ 时， $f(x)$ 在区间 $[1, e]$ 上单调递增， $f(x)_{\min} = f(1) > 0$ ，满足题意，

综上所述，实数 a 的取值范围是： $0 < a < \sqrt{e}$ .

【点评】本题是导数在函数中的综合运用，考查运用导数求单调区间，求极值，求最值，考查分类讨论的思想方法，同时应注意在闭区间内只有一个极值，则一定为最值的结论的运用.

【第32题】

(2018 秋·芜湖期末) 已知函数 $f(x)=x^{2}-a\ln x-1$ ( $a \in R$ ).

(1) 求 $f(x)$ 的极值点;

(2) 若函数 $f(x)$ 在区间 $(0,1)$ 内无零点，求 a 的取值范围.

【分析】（1）求出函数的导数，通过讨论 $a$ 的范围，求出函数的单调区间，求出函数的极值点即可；

（2）求出函数的导数，通过讨论 $a$ 的范围，求出函数的单调区间，从而确定是否存在零点，进而判断 $a$ 的范围.

【解答】解：（1） $f'(x)=2x-\frac{a}{x}=\frac{2x^{2}-a}{x}$ （x>0），

当 $a \leq 0$ 时， $f'(x) > 0$ ， $f(x)$ 在 $(0, +\infty)$ 递增，

当 $a > 0$ 时，令 $f^{\prime}(x) > 0$ ，解得 $x > \sqrt{\frac{a}{2}}$ 

故 $f(x)$ 在 $\left(0, \sqrt{\frac{a}{2}}\right)$ 递减，在 $\left(\sqrt{\frac{a}{2}}, +\infty\right)$ 递增，

故 $x = \sqrt{\frac{a}{2}}$ 是极小值点，无极大值点；

(2) $f'(x)=\frac{2x^{2}-a}{x}$ (0<x<1), 

$$
\because 0 <   x <   1, \therefore 0 <   2 x ^ {2} <   2,
$$

当 $a \leq 0$ 时， $f'(x) > 0$ ， $f(x)$ 在 $(0,1)$ 递增，

故 $f(x) < f(1) = 0$ ，函数无零点，符合题意；

当 $a \geq 2$ 时， $f'(x) < 0$ ， $f(x)$ 在 $(0,1)$ 递减，

故 $f(x) > f(1) = 0$ ，函数无零点，符合题意；

当 $0 < a < 2$ 时，存在 $x_0 = \sqrt{\frac{a}{2}} \in (0,1)$ ，使得 $f'(x_0) = 0$ 

故 $f(x)$ 在 $\left(0, \sqrt{\frac{a}{2}}\right)$ 递减，在 $\left(\sqrt{\frac{a}{2}}, 1\right)$ 递增，

又 $0 < \mathrm{e}^{-\frac{1}{a}} < 1$ ， $f\left(\mathrm{e}^{-\frac{1}{a}}\right) > 0$ ， $f\left(\sqrt{\frac{a}{2}}\right) < f(1) = 0$ 

故 $f(x)$ 在 $(0,1)$ 有零点，不合题意；

综上，若函数 $f(x)$ 在区间 $(0,1)$ 内无零点，则 $a \geq 2$ 或 $a \leq 0$ .

【点评】本题考查了函数的单调性，极值问题，考查导数的应用以及函数零点问题，考查分类讨论思想，转化思想，是一道综合题.

【第33题】

(2019·周至县一模) 已知函数 $f(x)=\frac{1}{2}x^{2}-a^{2}\ln x(a>0)$ .

(1) 求 $f(x)$ 的单调区间；

(2) 若 $f(x)$ 在 $[1, e]$ 上没有零点，求 a 的取值范围.

【分析】（1）求出 $f'(x)$ ，解不等式 $f'(x)>0$ ， $f'(x)<0$ ，即可求出 $f(x)$ 的单调区间；

（2）用导数求出函数 $f(x)$ 在区间 $[1, e]$ 上没有零点，只需在 $[1, e]$ 上 $f(x)_{\min} > 0$ 或

$f(x)_{\max} < 0$ ，分类讨论，根据导数和函数的最值得关系即可求出.

【解答】解：（1） $f'(x)=x-\frac{a^{2}}{x}=\frac{x^{2}-a^{2}}{x}(x>0)$ .

令 $f'(x)>0$ ，解得 x>a ;

令 $f'(x)<0$ ，解得 0<x<a ;

∴函数 $f(x)$ 的单调增区间为 $(a, +\infty)$ ，单调减区间为 $(0, a)$ .

(2) 要使 $f(x)$ 在 $[1, e]$ 上没有零点，

只需在 $[1, \mathrm{e}]$ 上 $f(x)_{\min} > 0$ 或 $f(x)_{\max} < 0$ 

又 $f(1) = \frac{1}{2} > 0$ ，只需在区间 $[1, e]$ 上， $f(x)_{\min} > 0$ 。

①当 $a \geq e$ 时， $f(x)$ 在区间 $[1, e]$ 上单调递减，则 $f(x)_{\min} = f(e) = \frac{1}{2}e^{2} - a^{2} > 0$ ，

解得 $0 < a < \frac{\sqrt{2}}{2}\mathrm{e}$ 与 $a \geq \mathrm{e}$ 矛盾.

②当 $1 < a < \mathrm{e}$ 时， $f(x)$ 在区间 $[1, a)$ 上单调递减，在区间 $(a, \mathrm{e}]$ 上单调递增，

$$
f (x) _ {\min} = f (a) = \frac {1}{2} a ^ {2} (1 - 2 \ln a) > 0,
$$

解得 $0 < a < \sqrt{\mathrm{e}}$ 

$$
\therefore 1 <   a <   \sqrt {\mathrm{e}}.
$$

③当 $0 < a \leq 1$ 时， $f(x)$ 在区间 $[1, e]$ 上单调递增，

$f(x)_{\min}=f(1)>0$ ，满足题意.

综上所述，实数 a 的取值范围是： $0 < a < \sqrt{e}$ .

【点评】本题是导数在函数中的综合运用，考查运用导数求单调区间，求极值，求最值，考查分类讨论的思想方法，同时应注意在闭区间内只有一个极值，则一定为最值的结论的运用.

【第34题】

(2019·西安一模) 已知函数 $f(x)=ax^{2}+2x+ax+\ln x$ ， $(a\in\mathbf{R})$ 

（1）讨论函数 $f(x)$ 的单调性；

（2）设 $g(x) = \frac{x - 2\mathrm{e}^x}{\mathrm{e}^x}$ ，若对任意给定的 $x_0\in (0,2]$ ，关于 $x$ 的函数 $y = f(x) - g(x_0)$ 在

$(0, \mathrm{e}]$ 上有两个不同的零点，求实数 $a$ 的取值范围。（其中 $\mathbf{e}$ 为自然对数的底数）

【分析】（1）求出函数的导数，通过讨论 $a$ 的范围，求出函数的单调区间即可；

(2) 求出 $g(x)$ 的导数，根据函数的单调性求出 a 的范围即可.

【解答】解：（1）∵函数 $f(x)=ax^{2}+2x+ax+\ln x$ ， $(a\in\mathbf{R})$ .

$\therefore f^{\prime}(x) = \frac{1}{x} +2ax + 2 + a = \frac{(2x + 1)(ax + 1)}{x},\quad x > 0,$ 

当 $a = 0$ 时， $f'(x) = \frac{2x + 1}{x} > 0$ ， $f(x)$ 在 $(0, +\infty)$ 单调递增.

当 $a > 0$ 时， $f'(x) > 0$ ， $f(x)$ 在 $(0, +\infty)$ 单调递增.

当 a<0 时，令 $f'(x)>0$ ，解得： $0<x<-\frac{1}{a}$ 

令 $f'(x) < 0$ ，解得： $x > -\frac{1}{a}$ ，

故 $f(x)$ 在 $\left(0, -\frac{1}{a}\right)$ 递增，在 $\left(-\frac{1}{a}, +\infty\right)$ 递减.

(2) $\because g(x) = \frac{x}{\mathrm{e}^x} - 2, \therefore g'(x) = \frac{1 - x}{\mathrm{e}^x}, x \in (-\infty, 1)$ , 

$g'(x)>0,\quad g(x)$ 单递增，

$x \in (1, +\infty)$ 时， $g'(x) < 0$ ， $g(x)$ 单调递减，

∴ $x \in (0, e]$ 时， $g(x)$ 的值域为 $\left(-2, \frac{1}{e} - 2\right]$ ,

由已知 $\left\{\begin{aligned}0&<-\frac{1}{a}<e\\ f\left(-\frac{1}{a}\right)&>g(x)_{\max}\\ f(e)&\leq-2\end{aligned}\right.$ 

由 $f(\mathrm{e}) = 1 + ae^2 +2\mathrm{e} + ae\leq -2$ ，得 $a\leq -\frac{2\mathrm{e} + 3}{\mathrm{e}^2 + \mathrm{e}}$ 

$f\left(-\frac{1}{a}\right) = \ln \left(-\frac{1}{a}\right) + \frac{1}{a} -\frac{2}{a} -1 > \frac{1}{e} -2,$ 

$$
\therefore - \ln (- a) - \frac {1}{a} + 1 > \frac {1}{\mathrm{e}}, \quad \ln (- a) + \frac {1}{a} + \frac {1}{\mathrm{e}} - 1 <   0,
$$

令 $h(x) = \ln (-x) + \frac{1}{x} +\frac{1}{\mathrm{e}} -1$ ，则 $h(x)$ 单调递减，

而 $h(-\mathrm{e}) = 0$ ， $\therefore a\in (-\mathrm{e},0)$ 

综上，实数 $a$ 的取值范围 $\left(-\mathrm{e}, - \frac{2\mathrm{e} + 3}{\mathrm{e}^2 + \mathrm{e}}\right)$ 

【点评】本题考查函数的单调性、最值问题，考查导数的应用以及转化思想，考查运用求解能力，是中档题.

【第35题】

(2018 秋·龙岩期末) 已知函数 $f(x)=x^{2}-ax-a\ln(x-1)+2a$ （ $a\in R$ ）.

(1) 讨论 $f(x)$ 的单调性;

（2）令函数 $g(x) = f(x) + \mathrm{e}^{x - 2} - x^2 + (a - 1)\ln (x - 1)$ ，若函数 $g(x)$ 有且只有一个零点 $x_0$ ，试判断 $x_0$ 与3的大小，并说明理由.

【分析】（1）由 $f'(x) = 2x - a - \frac{a}{x - 1} = \frac{2x\left(x - \frac{a + 2}{2}\right)}{x - 1}$ （ $x > 1$ ），分 $\frac{a + 2}{2} \leq 1$ 和 $\frac{a + 2}{2} > 1$ 两类分析函数的单调性；

（2）函数 $g(x)=f(x)+\mathrm{e}^{x-2}-x^{2}+(a-1)\ln(x-1)=\mathrm{e}^{x-2}-ax-\ln(x-1)+2a$ ，求其导函数，
可得 $g'(x)=\mathrm{e}^{x-2}-a-\frac{1}{x-1}$ ，令 $h(x)=g'(x)$ ，对 $h(x)$ 求导，分析可得 $g'(x)$ 在 $(1,+\infty)$ 上有唯一零点 $x_{1}$ ，结合已知可得 $x_{0}=x_{1}$ ，则 $\left\{\begin{aligned}g'(x_{0})&=0\\ g(x_{0})&=0\end{aligned}\right.$ 

由此可得 $\left(3 - x_0\right)\mathrm{e}^{x_0 - 2} - \ln \left(x_0 - 1\right) + 1 - \frac{1}{x_0 - 1} = 0$ 

令 $t(x) = (3 - x)\mathrm{e}^{x - 2} - \ln (x - 1) + 1 - \frac{1}{x - 1}$ （ $x > 1$ ）.

再利用导数判断其单调性，结合函数零点的判定可得 $x_0 < 3$ 。

【解答】解：（1） $f'(x)=2x-a-\frac{a}{x-1}=\frac{2x\left(x-\frac{a+2}{2}\right)}{x-1}$ （x>1），

当 $\frac{a + 2}{2} \leq 1$ ，即 $a \leq 0$ 时， $f'(x) > 0$ 在 $(1, +\infty)$ 上恒成立， $f(x)$ 在 $(1, +\infty)$ 上单调递增；当 $\frac{a + 2}{2} > 1$ ，即 $a > 0$ 时，若 $x \in \left(1, \frac{a + 2}{2}\right)$ ，则 $f'(x) < 0$ ，若 $x \in \left(\frac{a + 2}{2}, +\infty\right)$ ，则 $f'(x) > 0$ ，

$\therefore f(x)$ 在 $\left(1, \frac{a + 2}{2}\right)$ 上单调递减，在 $\left(\frac{a + 2}{2}, +\infty\right)$ 上单调递增；

(2) 函数 $g(x)=f(x)+\mathrm{e}^{x-2}-x^{2}+(a-1)\ln(x-1)=\mathrm{e}^{x-2}-ax-\ln(x-1)+2a$ 

则 $g^{\prime}(x) = \mathrm{e}^{x - 2} - a - \frac{1}{x - 1}$ ，易知 $g^{\prime}(x)$ 在 $(1, + \infty)$ 上单调递增，

当 $x > 1$ 且 $x \to 1$ 时， $g'(x) \to -\infty$ ， $x \to +\infty$ ， $g'(x) \to +\infty$ ，

$\therefore g'(x)$ 在 $(1,+\infty)$ 上有唯一零点 $x_{1}$ ,

当 $x \in (1, x_1)$ 时， $g'(x) < 0$ ，当 $x \in (x_1, +\infty)$ 时， $g'(x) > 0$ 。

$$
\therefore g (x) _ {\min} = g \left(x _ {1}\right),
$$

由已知函数 $g(x)$ 有且只有一个零点 $x_{0}$ ，则 $x_{0}=x_{1}$ .

$\therefore \left\{ \begin{array}{l} g'(x_0) = 0 \\ g(x_0) = 0 \end{array} \right.$ , 即 $\left\{ \begin{array}{l} \mathrm{e}^{x_0 - 2} - a - \frac{1}{x_0 - 1} = 0 \\ \mathrm{e}^{x_0 - 2} - ax_0 - \ln (x_0 - 1) + 2a = 0 \end{array} \right.$ ,

消 $a$ 得，

$$
\mathrm{e} ^ {x _ {0} - 2} - \ln (x _ {0} - 1) - \left(\mathrm{e} ^ {x _ {0} - 2} - \frac {1}{x _ {0} - 1}\right) x _ {0} + 2 \left(\mathrm{e} ^ {x _ {0} - 2} - \frac {1}{x _ {0} - 1}\right) = 0,
$$

$$
\left(3 - x _ {0}\right) \mathrm{e} ^ {x _ {0} - 2} - \ln \left(x _ {0} - 1\right) + 1 - \frac {1}{x _ {0} - 1} = 0,
$$

$$
\text { 令 } t (x) = (3 - x) \mathrm{e} ^ {x - 2} - \ln (x - 1) + 1 - \frac {1}{x - 1} (x > 1).
$$

则 $t'(x)=(2-x)\left[\mathrm{e}^{x-2}+\frac{1}{(x-1)^{2}}\right]$ .

∴ $x \in (1,2)$ 时， $t'(x) > 0$ ， $x \in (2,+\infty)$ 时， $t'(x) < 0$ 。

∴ $t(x)$ 在 $(2,+\infty)$ 上单调递减.

$$
\because t (2) = 1 > 0, \quad t (3) = - \ln 2 + \frac {1}{2} <   0,
$$

∴ $t(x)$ 在 $(2,3)$ 上有一个零点，在 $(3,+\infty)$ 上无零点.

若 $t(x)$ 在 $(1,2)$ 上有一个零点，则该零点必小于3.

综上， $x_0 < 3$ 

【点评】本题考查了利用导数研究函数的单调性，考查函数零点的判定，考查了推理能力与计算能力，属于难题.

【题型八：极值点偏移】

【第36题】

(2016•新课标1) 已知函数 $f(x)=(x-2)e^{x}+a(x-1)^{2}$ 有两个零点.

(1) 求 a 的取值范围;

（2）设 $x_{1}$ ， $x_{2}$ 是 $f(x)$ 的两个零点，证明： $x_{1} + x_{2} < 2$ ：

【分析】（1）由函数 $f(x)=(x-2)\mathrm{e}^{x}+a(x-1)^{2}$ 可得：

$f'(x)=(x-1)e^{x}+2a(x-1)=(x-1)(e^{x}+2a)$ ，对a进行分类讨论，综合讨论结果，可得答案.

（2）设 $x_{1}$ ， $x_{2}$ 是 $f(x)$ 的两个零点，则 $-a = \frac{(x_1 - 2)\mathrm{e}^{x_1}}{(x_1 - 1)^2} = \frac{(x_2 - 2)\mathrm{e}^{x_2}}{(x_2 - 1)^2}$ ，令

$g(x)=\frac{(x-2)e^{x}}{(x-1)^{2}}$ ，则 $g(x_{1})=g(x_{2})=-a$ ，分析 $g(x)$ 的单调性，令 m>0，则

$g(1 + m) - g(1 - m) = \frac{m + 1}{m^2}\mathrm{e}^{1 - m}\left(\frac{m - 1}{m + 1}\mathrm{e}^{2m} + 1\right),$ 

设 $h(m)=\frac{m-1}{m+1}\mathrm{e}^{2m}+1,\quad m>0$ ，利用导数法可得 $h(m)>h(0)=0$ 恒成立，即

$g(1 + m) > g(1 - m)$ 恒成立，令 $m = 1 - x_{1} > 0$ ，可得结论.

【解答】解：（1）∵函数 $f(x)=(x-2)\mathrm{e}^{x}+a(x-1)^{2}$ ,

$$
\therefore f ^ {\prime} (x) = (x - 1) \mathrm{e} ^ {x} + 2 a (x - 1) = (x - 1) (\mathrm{e} ^ {x} + 2 a),
$$

①若 a=0 ，那么 $f(x)=0\Leftrightarrow(x-2)\mathrm{e}^{x}=0\Leftrightarrow x=2$ 

函数只有唯一的零点2，不合题意；

②若 a > 0 ，那么 $e^{x} + 2a > 0$ 恒成立，

当 x<1 时， $f'(x)<0$ ，此时函数为减函数；

当 x > 1 时， $f'(x) > 0$ ，此时函数为增函数；

此时当 $x = 1$ 时，函数 $f(x)$ 取极小值 $-\mathbf{e}$ ，

由 $f(2)=a>0$ ，可得：函数 $f(x)$ 在 x>1 存在一个零点；

当 x<1 时， $e^{x}<e$ ，x-2<-1<0，

$$
\therefore f (x) = (x - 2) \mathrm{e} ^ {x} + a (x - 1) ^ {2} > (x - 2) \mathrm{e} + a (x - 1) ^ {2} = a (x - 1) ^ {2} + \mathrm{e} (x - 1) - \mathrm{e},
$$

令 $a(x - 1)^2 + \mathrm{e}(x - 1) - \mathrm{e} = 0$ 的两根为 $t_1, t_2$ ，且 $t_1 < t_2$ ，

则当 $x < t_{1}$ ，或 $x > t_{2}$ 时， $f(x) > a(x - 1)^{2} + \mathrm{e}(x - 1) - \mathrm{e} > 0$ 

故函数 $f(x)$ 在 $x < 1$ 时存在一个零点；

即函数 $f(x)$ 在 $\mathbf{R}$ 上存在两个零点，满足题意；

③若 $-\frac{\mathrm{e}}{2} < a < 0$ ，则 $\ln (-2a) < \ln \mathrm{e} = 1$ ，

当 $x < \ln (-2a)$ 时， $x - 1 < \ln (-2a) - 1 < \ln e - 1 = 0$ 

$$
\mathrm{e} ^ {x} + 2 a <   \mathrm{e} ^ {\ln (- 2 a)} + 2 a = 0,
$$

即 $f'(x)=(x-1)(\mathrm{e}^{x}+2a)>0$ 恒成立，故 $f(x)$ 单调递增，

当 $\ln(-2a)<x<1$ 时，x-1<0， $e^{x}+2a>e^{\ln(-2a)}+2a=0$ ，

即 $f'(x) = (x - 1)(\mathrm{e}^x + 2a) < 0$ 恒成立，故 $f(x)$ 单调递减，

当 x>1 时，x-1>0， $e^{x}+2a>e^{\ln(-2a)}+2a=0$ ，

即 $f'(x) = (x - 1)(\mathrm{e}^x + 2a) > 0$ 恒成立，故 $f(x)$ 单调递增，

故当 $x = \ln (-2a)$ 时，函数取极大值，

$$
f (\ln (- 2 a)) = [ \ln (- 2 a) - 2 ] (- 2 a) + a [ \ln (- 2 a) - 1 ] ^ {2} = a \left\{\left[ \ln (- 2 a) - 2 \right] ^ {2} + 1 \right\} <   0
$$

函数 $f(x)$ 在 $\mathbf{R}$ 上至多存在一个零点，不合题意；

④若 $a = -\frac{\mathrm{e}}{2}$ ，则 $\ln (-2a) = 1$ ，

当 $x < 1 = \ln(-2a)$ 时，x - 1 < 0， $e^{x} + 2a < e^{\ln(-2a)} + 2a = 0$ ，

即 $f'(x) = (x - 1)(\mathrm{e}^x + 2a) > 0$ 恒成立，故 $f(x)$ 单调递增，

当 x>1 时，x-1>0， $e^{x}+2a>e^{\ln(-2a)}+2a=0$ ，

即 $f'(x)=(x-1)(\mathrm{e}^{x}+2a)>0$ 恒成立，故 $f(x)$ 单调递增，故函数 $f(x)$ 在 R 上单调递增，

函数 $f(x)$ 在 $\mathbf{R}$ 上至多存在一个零点，不合题意；

⑤若 $a < -\frac{\mathrm{e}}{2}$ ，则 $\ln (-2a) > \ln \mathrm{e} = 1$ ，

当 x<1 时，x-1<0， $e^{x}+2a<e^{\ln(-2a)}+2a=0$ ，

即 $f'(x) = (x - 1)(\mathrm{e}^x + 2a) > 0$ 恒成立，故 $f(x)$ 单调递增，

当 $1 < x < \ln (-2a)$ 时， $x - 1 > 0$ ， $\mathrm{e}^x + 2a < \mathrm{e}^{\ln (-2a)} + 2a = 0$ 

即 $f'(x) = (x - 1)(\mathrm{e}^x + 2a) < 0$ 恒成立，故 $f(x)$ 单调递减，

当 $x > \ln(-2a)$ 时，x - 1 > 0， $e^{x} + 2a > e^{\ln(-2a)} + 2a = 0$ ，

即 $f'(x)=(x-1)(e^{x}+2a)>0$ 恒成立，故 $f(x)$ 单调递增，

故当 $x = 1$ 时，函数取极大值，

由 $f(1) = -\mathrm{e} < 0$ 得：

函数 $f(x)$ 在 R 上至多存在一个零点，不合题意；

综上所述，a 的取值范围为 $(0, +\infty)$ .

证明：（2）∵ $x_{1}$ ， $x_{2}$ 是 $f(x)$ 的两个零点，

$\therefore f(x_{1})=f(x_{2})=0$ ，且 $x_{1}\neq1$ ，且 $x_{2}\neq1$ ，

则 $-a=\frac{(x_{1}-2)\mathrm{e}^{x_{1}}}{(x_{1}-1)^{2}}=\frac{(x_{2}-2)\mathrm{e}^{x_{2}}}{(x_{2}-1)^{2}}$ 

令 $g(x) = \frac{(x - 2)e^x}{(x - 1)^2}$ ，则 $g(x_{1}) = g(x_{2}) = -a$ ，

$\because g^{\prime}(x) = \frac{\left[(x - 2)^{2} + 1\right]e^{x}}{(x - 1)^{3}},$ 

∴ 当 x<1 时， $g'(x)<0$ ， $g(x)$ 单调递减；

当 x>1 时， $g'(x)>0$ ， $g(x)$ 单调递增；

设 $m > 0$ ，则 $g(1 + m) - g(1 - m) = \frac{m + 1}{m^2}\mathrm{e}^{1 - m}\left(\frac{m - 1}{m + 1}\mathrm{e}^{2m} + 1\right)$ 

设 $h(m) = \frac{m - 1}{m + 1}\mathrm{e}^{2m} + 1$ ， $m > 0$ 

则 $h'(m)=\frac{2m^{2}}{(m+1)^{2}}e^{2m}>0$ 恒成立，

即 $h(m)$ 在 $(0, +\infty)$ 上为增函数，

$h(m)>h(0)=0$ 恒成立，

即 $g(1 + m) > g(1 - m)$ 恒成立，

令 $m=1-x_{1}>0$ 

则 $g(1 + 1 - x_1) > g(1 - 1 + x_1) \Leftrightarrow g(2 - x_1) > g(x_1) = g(x_2) \Leftrightarrow 2 - x_1 > x_2$ 

即 $x_{1} + x_{2} < 2$ 

【点评】本题考查的知识点是利用导数研究函数的极值，函数的零点，分类讨论思想，难度较大.
