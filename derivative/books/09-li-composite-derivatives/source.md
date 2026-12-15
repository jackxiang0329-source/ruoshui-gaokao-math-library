![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ac6f765e-311a-441a-be1a-7b7488ee916c/a5eb5765a44a07449b70a574935a98bbb0582b6d9863df929fa281556a0cc123.jpg)


# 中学数学辅导丛书

# 复合函数的导数

李辉 邵贻萍 编

黑龙江科学技术出版社

书号：13217·108

定价：0.40元
# 复合函数的导数

# Fuhe Hanshu De Daoshu

李辉编

黑龙江科学技术出版社

一九八四年·哈尔滨

责任编辑：张宪臣

封面设计：仁之

复合函数的导数

李辉编

黑龙江科学技术出版社出版

(哈尔滨市南岗区分部街28号)

黑龙江新华印刷厂印刷·黑龙江省新华书店发行

· 开本 787×1092 毫米 1/32·印张 3·字数 60 千

1984年8月第一版·1984年8月第一次印刷

印数：1—45,000

书号：13217·108

定价：0.40元

## 前言

根据《全日制重点中学数学教学大纲(草案)》规定，中学数学教材增加了行列式、矩阵、向量、集合、逻辑代数、概率和微积分等内容。为了帮助广大中学师生正确理解和掌握这些新内容，我们组织编写了这套《中学数学辅导丛书》。它包括行列式、矩阵和线性方程组、向量、集合、逻辑代数、极限与连续、复合函数的导数、导数的应用、不定积分、定积分的应用、随机变量等。

这套丛书密切结合现行全日制六年制重点中学数学课本，全面地介绍了课本中增加的新内容，并适当地做了拓宽和加深，以利于教学使用。

由于我们编写丛书的经验不足和水平有限，不妥之处在所难免，敬请读者提出宝贵意见，以便今后改进，使本丛书成为广大中学师生有益的参考书。

葛棠 戴再平 韩殿发

一九八二年十月

## 目录

一、复合函数……1
二、复合函数的导数……6
三、反函数的导数……25
四、对数求导法……31
五、复合函数的微分……39
六、隐函数的导数……45
七、参数方程所确定的函数的导数……65
练习题答案……85

## 一、复合函数

在一个自然现象或生产过程中，两个变量间的关系有时

不是直接的，而是通过另一个（或几个）中间变量为媒介联系起来的。例如，图1-1是一个偏心驱动机构，当曲柄 $OA = a$ 绕定轴 $O$ 以等角速度 $\omega$ 旋转时，滑块 $A$ 在滑道 $BC$ 内滑动，从而带动柱塞 $E$ 沿竖直导轨作上下往复运动来进行工作，这种运动叫做简谐运动，如果要研究柱塞 $E$ 运动的速度和加速度，首先必须建立柱塞 $E$ 的位移与时间之间的函数关系。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/9debbec3095a79abbbaa171ad8f469cd3da8a99517c2de8bab0bfa724682a633.jpg)


设曲柄 OA 转动角度为 $\varphi$ ，柱塞 E 的位移为 S，由图 1-1 可见：

图1-1

$$
S = D A
$$

因为

$$
D A = O A \cdot \sin \varphi = a \sin \varphi .
$$

所以位移 S 是转角 $\varphi$ 的函数.

$$
S = a \sin \varphi (S = S (\varphi))
$$

由于曲柄 OA 以等角速度 $\omega$ 旋转，从而转角 $\varphi$ 是时间 $\hat{\varepsilon}$ 的函数

$$
\varphi = \omega t (\varphi = \varphi (t))\tag{2}
$$

这样，通过中间变量 $\varphi$ 为媒介，位移 S 就成了时间 t 的函数，将(2)式代入(1)式，就得到这个函数的表达式

$$
S = a \sin \varphi = a \sin \omega t (S = [ \varphi (t) ])
$$

这里 S 是 $\varphi$ 的函数，而 $\varphi$ 又是 t 的函数，从而 S 通过中间变量 $\varphi$ 的联系也是 t 的函数。这时我们就说 S 是 t 的复合函数。

一般地，如果变量 y 是变量 u 的函数， $y = y(u)$ ，而变量 u 又是变量 x 的函数 $u = u(x)$ ，且对于函数 $u(x)$ 定义域中每一个值 x 所对应的 u 的值都属于函数 $y(u)$ 的定义域，那么消去 u 后就有

$$
y = y [ u (x) ]
$$

我们把这个函数叫做由函数 $y = y(u)$ 和 $u = u(x)$ 复合而成的复合函数。 $u$ 称为中间变量。简单地说，所谓复合函数就是“函数的函数”。

例1 如果设 $y = \sqrt{u}$ ， $u = 1 - x^2$ ；那么这两个函数的复合函数是

$$
y = \sqrt {1 - x ^ {2}}
$$

显然，这个复合函数的定义域是闭区间 $[-1, 1]$ 。

例2 如果设 $y = \ln x, u = \sin x$ ; 那么这两个函数的复合函数是

$$
y = \ln \sin x
$$

函数的定义域是所有使 $\sin x > 0$ 的 $x$ 的集合，即

## $\{x\mid2n\pi<x<(2n+1)\pi\}$ (n为整数)

考虑复合函数的定义域是很重要的，因为不是任何两个函数都可以复合成一个复合函数的。如 $y = \arcsin u, u = x^2 + 2$ ；就不能复合成一个复合函数，因为对于 $u = x^2 + 2$ 的定义域 $(- \infty, \infty)$ 中任何 $x$ 值所对应的 $u$ 的值， $y = \arcsin u$ 都没有意义。

复合函数未必只复合一次，可能复合几次。例如， $y = u^2$ ， $u = \cos v$ ， $v = ax + + b$ ；经过两次复合便得到

$$
y = \cos^ {2} (a x + b)
$$

所以，复合函数不仅可以由两个函数复合而成，也可以由两个以上的函数逐步复合而成。

我们不仅要会将几个函数复合成一个函数，而且更重要的是，要善于将一个比较复杂的函数分解为几个简单的函数，即将一个复杂的函数，把它看作是由某些简单函数复合成的。这样就可使对复杂函数的研究变成对几个简单函数的研究，以便于使问题容易解决。如 $y = (ax^2 + bx + c)^3$ 。可以看作是 $y = u^3$ ， $u = ax^2 + bx + c$ 复合而成的。

例3 指出下列复合函数的复合过程：(1) $y = (1 + 2x^{3})^{4}$ ; (2) $y = \ln \frac{ax + b}{cx + d}$ ; (3) $y = \cos \sqrt{1 + x^2}$ ; (4) $y = \ln \operatorname{arctg} \frac{x}{2}$ .

解 (1) $y = (1 + 2x^3)^4$ 是由函数 $y = u^4$ 与函数 $u = 1 + 2x^3$ 复合而成的.

(2) $y = \ln \frac{ax + b}{cx + d}$ 是由函数 $y = \ln x$ 与函数 $y = \frac{ax + b}{cx + d}$ 复

合而成的。

(3) $y = \cos \sqrt{1 + x^2}$ 是由函数 $y = \cos u, u = \sqrt{v}$ 与 $v = 1 + x^2$ 复合而成的。

(4) $y = \ln \operatorname{arctg} \frac{x}{2}$ 是由函数 $y = \ln u$ , $u = \operatorname{arctg} v$ 与 $v = \frac{x}{2}$ 复合而成的.

例4 设 $f(x) = \frac{1}{1 + x^2}$ , $\varphi(x) = \sqrt{1 + x^2}$ , 求 $f[\varphi(x)]$ , $\varphi[f(x)]$ .

解 $f[\varphi (x)] = \frac{1}{1 + [\varphi(x)]^2} = \frac{1}{2 + x^2}$ 

$$
\begin{array}{r l} \varphi [ f x ] & = \sqrt {1 + [ f (x) ] ^ {2}} = \sqrt {1 + \left(\frac {1}{1 + x ^ {2}}\right) ^ {2}} \\ & = \frac {\sqrt {x ^ {4} + 2 x ^ {2} + 2}}{1 + x ^ {2}} \end{array}
$$

由此可见，复合函数的复合次序不能调换。

由基本初等函数（如幂函数、指数函数、对数函数、三角函数、反三角函数等）与常数经过有限次的四则运算与函数的复合步骤所构成，并且由一个式子表示的函数，叫做初等函数。如上面所例举的函数。

$y = a \sin \omega t, \quad y = \sqrt{1 + x^{2}}, \cdots, y = \ln \operatorname{arc} \operatorname{tg} \frac{x}{2}$ 等都是初等函数。

## 练习一

1. 指出下列复合函数的复合过程：

(1) $y = (1 + x + x^2)^{100}$ ; (2) $y = \sqrt[3]{\frac{1}{1 + x^2}}$ . 

(3) $y = a^{\sin^{2}x}$ ; (4) $y = \log_a \cos x^2$ ; 

(5) $y = (\arcsin \sqrt{1 - x^2})^2$ ; (6) $y = \arccos \sqrt{\ln(x^2 - 1)}$ . 

2. 设 $f(x) = \frac{1}{1 + x^2}$ ，求 $f(x^2 + 1)$ ， $f(t^2)$ ， $f(\sin y)$ .

3. 设 $f(x) = x^2, \varphi(x) = 2^x$ ，求 $f[\varphi(x)]$ ， $\varphi[f(x)]$ ， $f[f(x)]$ 。

## 二、复合函数的导数

函数 $y = f(x)$ 的导数 $f'(x)$ ，就是函数的改变量 $\Delta y$ 与自变量的改变量 $\Delta x$ 的比 $\frac{\Delta y}{\Delta x}$ 当 $\Delta x \to 0$ 时的极限。即

$$
f ^ {\prime} (x) = \lim _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {f (x + \Delta x) - f (x)}{\Delta x}
$$

用定义可求出某些简单函数的导数，或用基本初等函数的求导公式以及导数的四则运算法则可解决某些函数的求导问题。但要解决如 $y = \ln \sin x, y = e^{\mathrm{e}j\ln^{2}\frac{1}{x}}$ 等这样的复合函数的求导问题是很困难的，甚至是不可能的。这类问题在实际中是经常遇到的，因此有必要建立复合函数的求导公式。

首先分析一个简单的例子。

已知 $y = \sin 2t$ ，求 y 对 t 的导数。

可能有人认为，这个问题很简单，因为由正弦函数求导公式 $(\sin x)'=\cos x$ ，就可立即得去：

$$
(\sin 2 t) ^ {\prime} = \cos 2 t
$$

这个结论是不对的，因为由

$$
y = \sin 2 t = 2 \sin t \cdot \cos t
$$

根据乘积的求导法则，有

$$
\begin{array}{r l} y ^ {\prime} & = (\sin 2 t) ^ {\prime} = (2 \sin t \cdot \cos t) ^ {\prime} \\ & = 2 [ (\sin t) ^ {\prime} \cos t + \sin t (\cos t) ^ {\prime} ] \\ & = 2 (\cos^ {2} t - \sin^ {2} t) \\ & = 2 \cos 2 t. \end{array}
$$

可见， $\sin 2t$ 的导数应是 $2\cos 2t$ ，而不是 $\cos 2t$ 。那么究竟错在哪里呢？这是因为函数 $y = \sin 2t$ 是由

$$
y = \sin u \text {与} u = 2 t
$$

复合而成的复合函数，上面的错误在于，只是求出了函数 $y$ 对于中间变量 $u(u = 2t)$ 的导数，而我们要求的却是 $y$ 对自变量 $t$ 的导数，用 $y$ 对 $u$ 的导数来代替了 $y$ 对 $t$ 的导数。

由这个简单的例子可以看出,在研究复合函数的导数时,由于引进了中间变量,在求导时,一定要弄清楚是哪个变量对哪个变量求导.

由于这一复合函数比较简单, 因而它的导数容易求出, 而对于较复杂的复合函数, 应怎样求出其导数, 它的一般法则是什么呢? 普遍性存在于特殊性之中, 如果我们对以上例子进一步分析. $y = \sin 2t$ 是由 $y = \sin u$ 与 $u = 2t$ 复合而成的函数, 而 $y_{u}^{\prime} = (\sin u)^{\prime} = \cos u = \cos 2t$ , 又 $u_{t}^{\prime} = (2t)^{\prime} = 2$ , 我们就不难发现, $y_{u}^{\prime}$ 与 $u_{t}^{\prime}$ 的乘积 $y_{u}^{\prime} \cdot u_{t}^{\prime} = 2\cos 2t$ , 正好与用乘积的求导法则求得的结果一致, 即

$$
y _ {i} ^ {\prime} = y _ {u} ^ {\prime} \cdot u _ {t} ^ {\prime} = 2 \cos 2 t ^ {*}
$$

这就启发我们去考虑这样一个问题：对于可导函数 $y = y(u)$ 和 $u = u(x)$ 复合而成的复合函数 $y = [u(x)]$ ，是否仍有 $y_x' = y_u' \cdot u_x'$ 呢？下面我们就来研究这个问题。

当自变量 x 有改变量 $\Delta x$ 时，相应的中间变量 u 有改变量 $\Delta u$ .

$$
\Delta u = u (x + \Delta x) - u (x)
$$

对于 u 的改变量 $\Delta u$ ，相应的函数 $y = y(u)$ 又有改变量 $\Delta y$ 。

$$
\Delta y = y (u + \Delta u) - y (u)
$$

因为函数 $y = y(u)$ 在点 $u$ 的导数存在，所以

$$
\lim _ {\Delta_ {3} \rightarrow 0} \frac {\Delta y}{\Delta u} = y ^ {\prime} (u)
$$

因此，根据极限与无穷小之间的关系*，我们有

$$
\frac {\Delta y}{\Delta u} = y ^ {\prime} (u) + \alpha
$$

其中当 $\Delta u\to 0$ 时， $\alpha \rightarrow 0$ ，两边各乘以 $\Delta u\neq 0$ ，即得

$$
\Delta y = y ^ {\prime} (u) \cdot \Delta u + \alpha \cdot \Delta u
$$

因为 $u$ 是中间变量，所以 $\Delta u$ 可能为零。但当 $\Delta u = 0$ 时，显然上式左边的改变量 $\Delta y$ 为零，而上式右边不论 $\alpha$ 为任何值时也为零。因此，我们可以补充定义，当 $\Delta u = 0$ 时， $\alpha = 0$ 。这样使得不论 $\Delta u$ 是否为零，上式均成立。 $\pmb{u} = \pmb{u}(x)$ 在点 $x$ 处是连续的，即 $\Delta x \to 0$ 时 $\Delta u \to 0$ （不论 $\Delta u \to 0$ 的过程中，是否取0值），总有 $\alpha \to 0$ 。

再用 $\Delta x \neq 0$ 除上式两边，得

$$
\frac {\Delta y}{\Delta x} = y ^ {\prime} (v) \frac {\Delta u}{\Delta x} + \alpha \frac {\Delta u}{\Delta x}
$$

根据已知条件有

$$
\lim _ {\Delta x \rightarrow 0} \frac {\Delta v}{\Delta x} = u ^ {\prime} (x)
$$

$$
\begin{array}{r l}\lim _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x}&= \lim _ {\Delta x \rightarrow 1} \left[ y ^ {\prime} (u) - \frac {\Delta u}{\Delta x} + \alpha \frac {\Delta u}{\Delta x} \right]\\&= y ^ {\prime} (u) \cdot \lim _ {\Delta x \rightarrow 0} \frac {\Delta u}{\Delta x}\\y _ {c} ^ {\prime}&= y ^ {\prime} (u) \cdot u ^ {\prime} (x)\end{array}
$$

即

由上述可见，如果函数 $u = u(x)$ 在点 $x$ 处有导数 $u_{c}^{\prime} = u^{\prime}(x)$ ，函数 $y = y(u)$ 在对应点 $u$ 有导数 $y_{s}^{\prime} = y^{\prime}(u)$ ，则复合函数 $y = y[u(x)]$ 在该点 $x$ 也有导数，并且它等于导数 $y^{\prime}(u)$ 与导数 $u^{\prime}(x)$ 的乘积。

$$
y _ {u} ^ {\prime} = [ u (x) ] = y ^ {\prime} (u) \cdot u ^ {\prime} (x)
$$

或

$$
y _ {x} ^ {\prime} = y _ {x} ^ {\prime} \cdot u _ {x} ^ {\prime}
$$

这就是复合函数求导数的公式。（法则）

把这一公式同变量间的锁链关系

$$
y - u - x
$$

联系起来是很容易记忆的。从变化率的角度（ $y_x'$ 表示在点 $x$ 处因变量 $y$ 对自变量的变化率）来看，公式的意义也是明显的，因 $u_x'$ 是 $u$ 对 $x$ 的变化率，即 $x$ 每变化一单位时 $u$ 的改变量，而 $y_u'$ 是 $y$ 对 $u$ 的变化率，即 $u$ 每变化一单位时 $y$ 的改变量，那么 $y_u' \cdot u_x'$ 就是 $x$ 每变化一单位时 $y$ 的改变量，也就是 $y$ 对 $x$ 的变化率 $y_x'$ 了。

利用数学归纳法，我们可以把上述复合函数的求导公式推广到有限个函数复合而成的复合函数的求导公式。也就是说，复合函数的导数等于每个构成函数的导数的乘积。例如

$$
y = y (v), u = u (v), v = v (x). (y - v - v - x)
$$

则

$$
y _ {x} ^ {\prime} = y _ {x} ^ {\prime} \cdot u _ {x} ^ {\prime} \cdot v _ {x} ^ {\prime}
$$

因为大量的初等函数是以复合函数的形式出现的，所以复合函数求导数所遵循的这种“锁链规则”，在导数计算中起着极为重要的作用，必须牢固掌握。由上述公式可以看出，复合函数求导的关键在于把一个初等函数分解成基本初等函数复合的形式。在求导过程中，把基本初等函数设作中间变量，分别求导后连乘起来即可。

为了熟练掌握复合函数的求导，建议读者分三步进行：第一步，求导过程中的每一步都把中间变量写出来；第二步，比较熟练以后，摆脱引入中间变量的字母，但仍在算式中单独列出，按部就班地做；第三步，经过大量练习，对求导运算熟练了，只要做到心中有数，可直接写出求导结果。下面分别举例说明：

例1 求下列复合函数的导数：

(1) $y = \sin x^2;$ (2) $y = (1 + 2x^3)^4;$ 

(3) $y = \ln \frac{ax + b}{cx + d} (a, b, c, d \text{内常数})$ ; 

(4) $y = \sqrt[3]{x + \sqrt[3]{x}} \cdot$ 

解（1）设 $y = \sin u, u = x^2$ 

因为

$$
y _ {u} ^ {\prime} = (\sin u) _ {u} ^ {\prime} = \cos u
$$

$$
u _ {x} ^ {\prime} = (x ^ {2}) _ {x} ^ {\prime} = 2 x
$$

根据复合函数求导数的“锁链规则”，得

$$
y _ {x} ^ {\prime} = y _ {u} ^ {\prime} \cdot u _ {x} ^ {\prime} = \cos u \cdot 2 x = 2 x \cos x ^ {2}
$$

这里，由于 $y = \sin x^2$ 是 $x$ 的函数，中间变量 $u$ 仅仅是为了求导数而引入的，因此，在求出导数后，应把 $u$ 再换成 $x$ 

的函数。

(2) 设 $y = u^4$ , $u = 1 + 2u^3$ .

因为

$$
y _ {u} ^ {\prime} = (v b ^ {4}) _ {u} ^ {\prime} = 4 v b ^ {3}
$$

$$
n _ {x} = (1 + 2 x ^ {3}) _ {x} ^ {\prime} = 6 x ^ {2}
$$

根据“锁链规则”得

$$
\begin{array}{r l} y _ {x} ^ {\prime} & = y _ {u} ^ {\prime} \cdot u _ {x} ^ {\prime} = 4 u ^ {3} \cdot 6 x ^ {2} \\ & = 4 (1 + 2 x ^ {3}) ^ {3} \cdot 6 x ^ {2} = 2 4 x ^ {2} (1 + 2 x ^ {3}) ^ {3} \end{array}
$$

(3) 设 $y = \ln u, u = \frac{ax + b}{cx + d}$ .

$$
\begin{array}{r l} \therefore & y _ {x} ^ {\prime} = y _ {x} ^ {\prime} \cdot u _ {x} ^ {\prime} = (\ln u) _ {u} ^ {\prime} \cdot \left(\frac {a x + b}{c x + d}\right) _ {x} ^ {\prime} \\ & = \frac {1}{u} \cdot \frac {a d - b c}{(c x + d) ^ {2}} \\ & = \frac {c x + d}{a x + b} \cdot \frac {a d - b c}{(c x + d) ^ {2}} = \frac {a d - b c}{c x + d} \end{array}
$$

此例也可以利用对数性质，将函数作下列变形

$$
y = \ln \frac {a x + b}{c x + d} = \ln (a x + b) - \ln (c x + d)
$$

对于 $\ln (ax + b)$ ，其中间变量 $u = ax + b$ 有

$$
[ \ln (a x + b) ] ^ {\prime} = (\ln u) ^ {\prime} (a x + b) ^ {\prime} = \frac {a}{u} = \frac {a}{a x + b};
$$

对于 $\ln (cx + d)$ ，其中间变量 $u = cx + d$ ，有

$$
[ \ln (c x + d) ] ^ {\prime} = (\ln u) ^ {\prime} (c x + d) ^ {\prime} = \frac {c}{u} = \frac {c}{c x + d}
$$

所以

$$
\begin{array}{r l} \mathbf {y} _ {x} ^ {\prime} & = \left[ \ln \frac {a x + b}{c x + d} \right] ^ {\prime} = \frac {a}{a x + b} - \frac {c}{c x + d} \\ & = \frac {a d - b c}{(a x + b) (c x + d)} \end{array}
$$

(4) 对于无理函数的求导, 通常将根式化为指数的形式, 以利于计算。

$$
y = \sqrt [ 3 ]{x - \sqrt [ 3 ]{x}} = (x + x ^ {\frac {1}{3}}) ^ {\frac {1}{3}}
$$

设 $y = u^{\frac{1}{3}}$ ， $\pmb {u} = x + x^{\frac{1}{3}}$ 

$$
\begin{array}{r l} \therefore & y _ {x} ^ {\prime} = y _ {t} ^ {\prime} \cdot u _ {x} ^ {\prime}) = (u ^ {\frac {1}{3}}) ^ {\prime} \cdot (x + x ^ {\frac {1}{3}}) ^ {\prime} \\ & = \frac {1}{3} u ^ {- \frac {2}{3}} \left(1 + \frac {1}{3} x ^ {- \frac {2}{3}}\right) \\ & = \frac {1}{3} (x + x ^ {\frac {1}{3}}) ^ {- \frac {2}{3}} \left(1 + \frac {1}{3} x ^ {- \frac {2}{3}}\right) \end{array}
$$

若此结果仍用根式表示，则有

$$
\begin{array}{r l} \mathbf {y} _ {x} ^ {\prime} & = \frac {1 + \frac {1}{3 \sqrt [ 3 ]{x ^ {2}}}}{3 \sqrt [ 3 ]{(x + \sqrt [ 3 ]{x}) ^ {2}}} \\ & = \frac {1 + 3 \sqrt [ 3 ]{x ^ {2}}}{9 \sqrt [ 3 ]{\left[ x (x + \sqrt [ 3 ]{x}) \right] ^ {2}}} \end{array}
$$

例2 求下列函数的导数：

(1) $y = \ln (\cos x^2)$ ; (2) $y = \operatorname{tg}[\sin^3 (\cos^2 x)]$ . 

解（1）这是一个经过两次复合的复合函数，即

$$
y = \ln u, u = \cos v, v = x ^ {2}
$$

根据“锁链规则”有

$$
y _ {x} ^ {\prime} = y _ {u} ^ {\prime} \cdot u _ {u} ^ {\prime} \cdot v _ {x} ^ {\prime} = (\ln u) ^ {\prime} \cdot (\cos v) ^ {\prime} (x ^ {2}) ^ {\prime}
$$

$$
\begin{array}{l} = \frac {1}{u} (- \sin v) \cdot 2 x \\ = \frac {1}{\cos x ^ {2}} (- \sin x ^ {2}) \cdot 2 x \\ = - 2 x \operatorname{tg} x ^ {2} \end{array}
$$

(2) 这是一个经过四次复合的复合函数，即

$y = \operatorname{tg} u, \quad u = v^{3}, \quad v = \sin w, w = z^{2}, \quad z = \cos x$ 根据“锁链规则”有

$$
\begin{array}{r l} y & = y _ {x} ^ {\prime} \cdot u _ {x} ^ {\prime} \cdot v _ {w} ^ {\prime} \cdot w _ {z} ^ {\prime} \cdot z _ {x} ^ {\prime} \\ & = (\operatorname{tg} u) ^ {\prime} \cdot (v ^ {3}) ^ {\prime} \cdot (\sin w) ^ {\prime} \cdot (z ^ {2}) ^ {\prime} \cdot (\cos x) ^ {\prime} \\ & = \frac {1}{\cos^ {2} u} \cdot 3 v \cdot \cos w \cdot 2 z \cdot (- \sin x) \\ & = \frac {3 \sin^ {2} (\cos^ {2} x) \cdot \cos (\cos^ {2} x) \cdot 2 \cos x (- \sin x)}{\cos^ {2} [ \sin^ {3} (\cos^ {2} x) ]} \\ & = \frac {- 6 \sin^ {2} (\cos^ {2} x) \cos (\cos^ {2} x) \sin x \cos x}{\cos^ {2} [ \sin^ {3} (\cos^ {2} x) ]} \end{array}
$$

由此例可以看出，复合函数的求导并不复杂，只要抓住设置“中间变量”这个关键，然后应用求导的“锁链规则”，由外向里一层一层求导，只要不漏层就可得到正确结果。对于两重或多重的复合函数的求导，如果我们每次都把各中间变量依次列出，固然可以少出错误，但是书写麻烦实际求导时，只要分清哪些是中间变量并记住它们，可不必把它们一一写出来。

例3 求下列函数的导数：

(1) 

$$
y = \sqrt {\operatorname{tg} \frac {x}{2}}\tag{2}
$$

$$
y = e ^ {\sin x ^ {2} \frac {1}{x}}.
$$

解

$$
\begin{array}{r l} y ^ {\prime} & = \left(\sqrt {\operatorname{tg} \frac {x}{2}}\right) ^ {\prime} = \frac {1}{2 \sqrt {\operatorname{tg} \frac {x}{2}}} \cdot \left(\operatorname{tg} \frac {x}{2}\right) ^ {\prime} \\ & = \frac {1}{2 \sqrt {\operatorname{tg} \frac {x}{2}}} \cdot \sec^ {2} \frac {x}{2} \left(\frac {x}{2}\right) ^ {\prime} \\ & = \frac {1}{2 \sqrt {\operatorname{tg} \frac {x}{2}}} \sec^ {2} \frac {x}{2} \cdot \frac {1}{2} \\ & = \frac {\sec^ {2} \frac {x}{2}}{4 \sqrt {\operatorname{tg} \frac {x}{2}}} \end{array}
$$

$$
\begin{array}{r l} y ^ {\prime} & = [ e ^ {\sin^ {2} \frac {1}{x}} ] = e ^ {\sin^ {2} \frac {1}{x}} \cdot \left(\sin^ {2} \frac {1}{x}\right) ^ {\prime} \\ & \text {中间变量} \\ & = e ^ {\sin^ {2} \frac {1}{x}} 2 \sin \frac {1}{x} \cdot \left(\sin \frac {1}{x}\right) ^ {\prime} \\ & \text {中间变量} \\ & = e ^ {\sin^ {2} \frac {1}{x}} \cdot 2 \sin \frac {1}{x} \cos \frac {1}{x} \left(\frac {1}{x}\right) ^ {\prime} \\ & \text {中间变量} \\ & = e ^ {\sin^ {2} \frac {1}{x}} \cdot 2 \sin \frac {1}{x} \cos \frac {1}{x} \cdot \left(- \frac {1}{x ^ {2}}\right) \\ & = - \frac {1}{x ^ {2}} e ^ {\sin^ {2} \frac {1}{x}} \sin \frac {2}{x} \end{array} \tag {2}
$$

按以上方法求导，写起来也还有些麻烦，尤其是对于既包括有理运算，又是函数的复合结构这样较为复杂的函数。在我们对求导运算熟练以后，只要做到心中有数，就可直接写出求导结果，然后进行整理即可。

例4 求下列函数的导数：

(1) $y = \sqrt{x + \sqrt{x + \sqrt{x}}}; x$ 

(2) $y = \sin^2 [\cos^3 (\operatorname{tg}^4 x)]$ ; 

(3) $y = x \ln (x + \sqrt{x^2 + 1}) - \sqrt{x^2 + 1}$ ; 

(4) $y = \frac{1}{2} \operatorname{ctg}^{2} x + \ln \sin x.$ 

解

$$
\begin{array}{r l} y ^ {\prime} & = \frac {1}{2 \sqrt {x + \sqrt {x + \sqrt {x}}}} \times \\ & \times \left[ 1 + \frac {1}{2 \sqrt {x + \sqrt {x}}} \cdot \left(1 + \frac {1}{2 \sqrt {x}}\right) \right] \\ & = \frac {1 + 2 \sqrt {x} + 4 \sqrt {x} \cdot \sqrt {x + \sqrt {x}}}{8 \sqrt {x} \cdot \sqrt {x + \sqrt {x}} \cdot \sqrt {x + \sqrt {x + \sqrt {x}}}} \end{array} \tag {1}
$$

$$
\begin{array}{r l} y ^ {\prime} & = 2 \sin [ \cos^ {3} (\operatorname{tg} ^ {4} x) ] \cdot \cos [ \cos^ {3} (\operatorname{tg} ^ {4} x) ] \times \\ & \quad \times (- 3) \cos^ {2} (\operatorname{tg} ^ {4} x) \sin (\operatorname{tg} ^ {4} x) \times \\ & \quad \times 4 \operatorname{tg} ^ {2} x \cdot \sec^ {2} x \\ & = - 2 4 \operatorname{tg} ^ {3} x \sec^ {2} x \sin (\operatorname{tg} ^ {4} x) \sin [ \cos^ {3} (\operatorname{tg} ^ {4} x) ] \times \\ & \quad \times \cos^ {2} (\operatorname{tg} ^ {4} x) \cos [ \cos^ {3} (\operatorname{tg} ^ {4} x) ] \times \end{array} \tag {2}
$$

$$
\begin{array}{r l} y ^ {\prime} & = \ln (x + \sqrt {x ^ {2} + 1}) + x \times \\ & \times \frac {1}{x + \sqrt {x ^ {2} + 1}} \left(1 + \frac {x}{\sqrt {x ^ {2} + 1}}\right) - \frac {x}{\sqrt {x ^ {2} + 1}} \end{array} \tag {3}
$$

$$
\begin{array}{r l} & = \ln (x + \sqrt {x ^ {2} + 1}) + \frac {x}{x + \sqrt {x ^ {2} + 1}} \times \\ & \quad \times \frac {x + \sqrt {x ^ {2} + 1}}{\sqrt {x ^ {2} + 1}} - \frac {x}{\sqrt {x ^ {2} + 1}} \\ & = \ln (x + \sqrt {x ^ {2} + 1}) \end{array}
$$

$$
\begin{array}{r l} y ^ {\prime} & = \frac {1}{2} \cdot 2 \cdot \operatorname{ctg} x \cdot \left(- \frac {1}{\sin^ {2} x}\right) + \frac {1}{\sin x} \cdot \cos x \\ & = \operatorname{ctg} x \left(1 - \frac {1}{\sin^ {2} x}\right) \\ & = \operatorname{ctg} x \frac {- \cos^ {2} x}{\sin^ {2} x} \\ & = - \operatorname{ctg} ^ {3} x \end{array} \tag {4}
$$

在求复合函数的导数时，首先应注意审题，如果能利用代数恒等变形或三角恒等变形等将函数化简，然后再求导。这样可以使计算简化。

例5 求下列函数的导数

$$
y = \frac {x - \sqrt {x ^ {2} - 1}}{x + \sqrt {x ^ {2} - 1}};
$$

$$
y = \ln \frac {x ^ {4}}{\sqrt {x ^ {2} + 1}}.
$$

解

$$
\begin{array}{r l} \text {) } & \because y = \frac {x - \sqrt {x ^ {2} - 1}}{x + \sqrt {x ^ {2} - 1}} \\ & = \frac {(x - \sqrt {x ^ {2} - 1}) (x - \sqrt {x ^ {2} - 1})}{(x + \sqrt {x ^ {2} - 1}) (x - \sqrt {x ^ {2} - 1})} \\ & = (x - \sqrt {x ^ {2} - 1}) ^ {2} \end{array}
$$

$$
\therefore y ^ {i} = 2 (x - \sqrt {x ^ {2} - 1}) \left(1 - \frac {x}{\sqrt {x ^ {2} - 1}}\right)
$$

$$
= - \frac {2 (x - \sqrt {x ^ {2} - 1}) ^ {2}}{\sqrt {x ^ {2} - 1}}\tag{2}
$$

$$
\begin{array}{r l} \because & y = \ln \frac {x ^ {4}}{\sqrt {x ^ {2} + 1}} \\ & = \ln x ^ {4} - \ln \sqrt {x ^ {2} + 1} \\ & = 4 \ln x - \frac {1}{2} \ln (x ^ {2} + 1) \end{array}
$$

$$
\begin{array}{r l} \therefore y ^ {\prime} & = 4 \cdot \frac {1}{x} - \frac {1}{2} \cdot \frac {1}{(x ^ {2} + 1)} \cdot 2 x \\ & = \frac {4}{x} - \frac {x}{x ^ {2} + 1} \end{array}
$$

例6 求 $y = \ln (\cos^2 x + \sqrt{1 + \cos^4 x})$ 的导数。

解 设 $u = \cos^2 x$ ，代入上式，得

$$
y = \ln (u + \sqrt {1 + u ^ {2}})
$$

因而有

$$
\begin{array}{r l} y ^ {\prime} & = \frac {1}{u + \sqrt {1 + u ^ {2}}} \cdot (u + \sqrt {1 + u ^ {2}}) ^ {\prime} \\ & = \frac {1}{u + \sqrt {1 + u ^ {2}}} \left[ u ^ {\prime} + \frac {1}{2 \sqrt {1 + u ^ {2}}} (1 + u ^ {2}) ^ {\prime} \right] \\ & = \frac {1}{u + \sqrt {1 + u ^ {2}}} \left[ u ^ {\prime} + \frac {1}{2 \sqrt {1 + u ^ {2}}} (2 u \cdot u ^ {\prime}) \right] \\ & = \frac {u ^ {\prime}}{u + \sqrt {1 + u ^ {2}}} \left(1 + \frac {1}{\sqrt {1 + u ^ {2}}}\right) \\ & = \frac {u ^ {\prime}}{\sqrt {1 + u ^ {2}}} \end{array}
$$

$\because u = \cos^2 x, \therefore u' = -\sin 2x$ 代入上式，得

$$
y ^ {\prime} = \frac {- \sin 2 x}{\sqrt {1 + \cos^ {4} x}}
$$

例 7 已知函数 $f(u)$ 有导数 $f'(u)$ ，试求下列各函数的导数。

$$
f (\sin x); f (\ln x); f [ (x + a) ^ {n} ]; [ f (x + a) ] ^ {n}
$$

解 $[f(\sin x)]' = f'(\sin x) \cdot (\sin x)' = \cos x \cdot f'(\sin x)$ 

$$
[ f (\ln x) ] ^ {\prime} = f ^ {\prime} (\ln x) \cdot (\ln x) ^ {\prime} = \frac {1}{x} f ^ {\prime} (\ln x)
$$

$$
\begin{array}{r l} \left\{f [ x + a) ^ {n} ] \right\} ^ {\prime} & = f ^ {\prime} [ (x + a) ^ {n} ] \cdot [ (x + a) ^ {n} ] ^ {\prime} \\ & = f ^ {\prime} [ (x + a) ^ {n} ] \cdot n (x + a) ^ {n - 1} (x + a) \\ & = n (x + a) ^ {n - 1} f ^ {\prime} [ x + a) ^ {n} ] \end{array}
$$

$$
\begin{array}{r l} & {\left\{\left[ f (x + \alpha) \right] ^ {n} \right\} ^ {\prime}} \\ & {\qquad = n [ f (x + \alpha) ] ^ {n - 1} \bullet [ f (x + \alpha) ] ^ {\prime}} \\ & {\qquad = n [ f (x + \alpha) ] ^ {n - 1} f ^ {\prime} (x + \alpha) \bullet (x + \alpha) ^ {\prime}} \\ & {\qquad = n [ f (x + \alpha) ] ^ {n - 1} f ^ {\prime} (x + \alpha)} \end{array}
$$

例 8 指出下列各题计算中的错误，并写出正确答案。

(1) $(e^{-x})' = e^{-x}$ ; 

$$
\begin{array}{r l} & {(2) [ \ln \sin^ {2} (3 x + a) ] ^ {\prime}} \\ & {\qquad = \frac {1}{\sin^ {2} (3 x + a)} \cdot 2 \sin (3 x + a) \cos (3 x + a)} \end{array}
$$

解 错误都在于复合函数求导没有进行到底，正确作法是：

(1) $(e^{-x})' = e^{-x}(-x)' = -e^{-x}$ ; 

$$
\begin{array}{r l} & \text {(2)} [ \ln \sin^ {2} (3 x + a) ] ^ {\prime} \\ & = \frac {2 \sin (3 x + a) \cos (3 x + a)}{\sin^ {2} (3 x + a)} (3 x) ^ {\prime} \end{array}
$$

$$
= 6 \mathrm{ctg} (3 x + a)
$$

复合函数的求导是导数的重点内容。在求导过程中，必须分清函数的复合关系，函数由里到外逐次复合，求导时由外到里逐次求导。注意，一定要求到底，不要有遗漏。

我们知道，一个函数 $y = f(x)$ 的导数 $f'(x)$ 仍是 $x$ 的一个函数，称为 $f(x)$ 的导函数。如果导函数 $f'(x)$ 的导数存在，这个导数就叫做原来函数 $y = f(x)$ 的二阶导数。记作 $f''(x)$ 或 $y''$ 。

同理，如果 $y'' = f''(x)$ 的导数存在，其导数就叫做 $y = f(x)$ 的三阶导数。记作 $f'''(x)$ 或 $y'''$ 。

依此类推，如果 $y = f(x)$ 的 $(n - 1)$ 阶导数 $y^{(n - 1)} = f^{(n - 1)}(x)$ 的导数存在，其导数就叫做 $y = f(x)$ 的 $n$ 阶导数。记作 $f^{(n)}(x)$ 或 $y^{(n)}$ 。

我们常常把 $f'(x)$ 叫做一阶导数，二阶以上的导数都称为高阶导数。由定义可知，求高阶导数，只须反复运用求一阶导数的方法即可，并不需要新的公式。

例9 求下列各函数的高阶导数：

(1) $y = \frac{x}{\sqrt{1 - x^2}}$ 求 $y''$ ;

(2) $y = \sin x \sin 2x \sin 3x$ 求 $y''$ ;

(3) $y = x^{2}e^{2x}$ 求 $y'''$ 

(4) 若函数 $f(x)$ 有 $\pmb{n}$ 阶导数，求 $[f(a,c + b)]^{(n)}$ 。

解 (1) $y'=\left(\frac{x}{\sqrt{1-x^{2}}}\right)'=\frac{\sqrt{1-x^{2}}+\sqrt{1-x^{2}}}{1-x^{2}}$ 

$$
\begin{array}{r l} & = \frac {1}{\sqrt {1 - x ^ {2}} (1 - x ^ {2})} = (1 - x ^ {2}) ^ {- \frac {3}{2}} \\ & y ^ {\prime \prime} = [ (1 - x ^ {2}) ^ {- \frac {3}{2}} ] ^ {\prime} = - \frac {3}{2} (1 + x ^ {2}) ^ {- \frac {5}{2}} (- 2 x) \\ & = 3 x (1 - x ^ {2}) ^ {- \frac {5}{2}} = \frac {3 x}{(1 - x ^ {2}) ^ {2} \sqrt {1 - x ^ {2}}} \end{array}
$$

$$
\begin{array}{r l} y & = \sin x \sin 2 x \sin 3 x \\ & = - \frac {1}{2} \sin x (- 2 \sin 2 x \sin 3 x) \\ & = - \frac {1}{2} \sin x (\cos 5 x - \cos x) \\ & = - \frac {1}{4} (2 \sin x \cos 5 x - 2 \sin x \cos x) \\ & = \frac {1}{4} (\sin 2 x + \sin 4 x - \sin 6 x) \\ y ^ {\prime} & = \frac {1}{4} (\sin 2 x + \sin 4 x - \sin 6 x) ^ {\prime} \\ & = \frac {1}{2} (\cos 2 x + 2 \cos 4 x - 3 \cos 6 x) \\ y ^ {\prime \prime} & = (y ^ {\prime}) ^ {\prime} = - \sin 2 x - 4 \sin 4 x + 9 \sin 6 x \end{array} \tag {2}
$$

(3) 我们可以用积的求导法则逐阶的去求它的导数，但也可以用下述简便方法来求 $y'''$ :

设 $v = x^2$ ， $\pmb {v} = e^{2x}$ ，则 $y = u\upsilon$ ，于是有

(1) 

$$
\begin{array}{r l} & y ^ {\prime} = u ^ {\prime} v + u v ^ {\prime} \\ & y ^ {\prime \prime} = u ^ {\prime \prime} v + u ^ {\prime} v ^ {\prime} + u ^ {\prime} v ^ {\prime} + u v ^ {\prime \prime} \\ & \qquad = u ^ {\prime \prime} v + 2 u ^ {\prime} v ^ {\prime} + u v ^ {\prime \prime} \\ & y ^ {\prime \prime \prime} = u ^ {\prime \prime \prime} v + u ^ {\prime \prime} v ^ {\prime} + 2 (u ^ {\prime \prime} v + u ^ {\prime} v ^ {\prime \prime}) + u ^ {\prime} v ^ {\prime \prime} + u v ^ {\prime \prime \prime} \end{array}\tag{2}
$$

$$
= u ^ {\prime \prime \prime} v + 3 u ^ {\prime \prime} v ^ {\prime} + 3 u ^ {\prime} v ^ {\prime \prime} + u v ^ {\prime \prime \prime}\tag{3}
$$

$$
\because \quad u ^ {\prime} = 2 x, \quad u ^ {\prime \prime} = 2, \quad u ^ {\prime \prime \prime} = 0
$$

$$
v ^ {\prime} = 2 e ^ {2 x}, v ^ {\prime \prime} = 4 e ^ {2 x}, v ^ {\prime \prime \prime} = 8 e ^ {2 x}
$$

把它们代入(3)式，得

$$
\begin{array}{r l} y ^ {\prime \prime \prime} & = 3 \cdot 2 \cdot 2 e ^ {2 x} + 3 \cdot 2 x \cdot 4 \cdot e ^ {2 x} + x ^ {2} \cdot 8 e ^ {2 x} \\ & = 4 (3 + 6 x + 2 x ^ {2}) e ^ {2 x} \end{array}
$$

$$
\begin{array}{r l} & [ f (a x + b) ] ^ {\prime} = a f ^ {\prime} (a x + b) \\ & [ f (a x + b) ] ^ {\prime \prime} = a ^ {2} f ^ {\prime \prime} (a x + b) \\ & [ f (a x + b) ] ^ {\prime \prime \prime} = a ^ {3} f ^ {\prime \prime \prime} (a x + b) \\ & \dots \dots \end{array}
$$

每求一次导数，均只需乘以因子 $(ax + b)' = a$ ，所以

$$
[ f (a x + b) ] ^ {(n)} = a ^ {n} f ^ {(n)} (a x + b)
$$

例10 已知 $y = y[u(x)]$ ， $u'''(x)$ 存在，求 $y_{x}''$ .

解 $y_{x}^{\prime} = y^{\prime}(u)\cdot u^{\prime}(x)$ 

$\because y^{\prime}(u) = y^{\prime}[u(x)]$ ，即 $y^\prime (u)$ 是 $\pmb{x}$ 的可导函数。

$$
\therefore \quad y _ {x} ^ {\prime} (u) = y ^ {\prime \prime} (u) \cdot u ^ {\prime} (x)
$$

因此

$$
y _ {x} ^ {\prime \prime} = y ^ {\prime \prime} (u) \cdot u ^ {\prime 2} (x) + y ^ {\prime} (u) \cdot u ^ {\prime \prime} (x)
$$

$\because y^{\prime \prime}(u) = y^{\prime \prime}[u(x)]$ ，即 $y^{\prime \prime}(u)$ 是 $x$ 的可导函数。

$$
\therefore y _ {x} ^ {\prime \prime \prime} (u) = y ^ {\prime \prime \prime} (u) \cdot u ^ {\prime} (x)
$$

所以

$$
\begin{array}{r l} y _ {x} ^ {\prime \prime \prime} & = y ^ {\prime \prime \prime} (u) \cdot u ^ {\prime 3} (x) + 2 u ^ {\prime} (x) u ^ {\prime \prime} (x) y ^ {\prime \prime} (u) \\ & + y ^ {\prime \prime} (u) \cdot u ^ {\prime} (x) u ^ {\prime \prime} (x) + u ^ {\prime \prime \prime} (x) y ^ {\prime} (u) \\ & = y ^ {\prime \prime \prime} (u) u ^ {\prime 3} (x) + 3 u ^ {\prime} (x) u ^ {\prime \prime} (x) y ^ {\prime \prime} (u) \\ & + u ^ {\prime \prime \prime} (x) y ^ {\prime} (u) \end{array}
$$

例11 在第一节偏心驱动机构中，求柱塞 $E$ 运动的速度和加速度。

解 柱塞 E 的位移 S 和时间 t 的函数关系前面已经建立

$$
s = a \sin \omega t.
$$

因此

$$
v = s ^ {\prime} (t) = a \omega \cos \omega t
$$

$$
\boldsymbol {a} = \mathfrak {s} ^ {\prime \prime} (t) = (a \omega \cos \omega t) ^ {\prime} = - a \omega^ {2} \sin \omega t
$$

## 练习二

1. 下列各题计算是否正确？请对不正确的加以改正。

(1) $\left(\sin \frac{1}{x}\right)' = \cos \frac{1}{x};$ 

(2) $[\cos (1 - x)]' = \sin (1 - x);$ 

(3) $[x\ln (2x + 1)]' = (x)'[\ln (2x + 1)]' = \frac{1}{2x + 1}$ ; 

$$
\begin{array}{r l} (x + \sqrt {3 + 2 x}) ^ {\prime} & = \left(1 + \frac {1}{2 \sqrt {3 + 2 x}}\right) (3 + 2 x) ^ {\prime} \\ & = 2 \left(1 + \frac {1}{2 \sqrt {3 + 2 x}}\right). \end{array}
$$

2. 求下列函数的导数：

(1) $y = (x + 1)(x + 2)^{2}(x + 3)^{3}$ ; 

(2) $y = \frac{(1 - x)^p}{(1 + x)^q}$ ; 

(3) $y = x \sqrt{1 + x^2}$ ; 

(4) $y = \sqrt{\frac{1 + x^2}{1 - x^2}}$ ; 

(5) $y = \sqrt{x + \sqrt{x}}$ ; 

(6) $y = \sin^n x \cos nx;$ 

(7) $y = \operatorname{tg}\frac{1 + x}{1 - x}$ ; 

(8) $y = \frac{\sin^2 x}{\sin x^2}$ ; 

(9) $y = \operatorname{tg}\frac{x}{2} - \operatorname{ctg}\frac{x}{2};$ 

(10) $y = \sec^2\frac{x}{a} + \csc^2\frac{x}{a};$ 

(11) $y = \sin [\cos^2 (\operatorname{tg}^3 x)]$ ; 

(12) $y = \sin (x e^{x})$ ; 

(13) $y = 2^{\operatorname{tg}\frac{1}{x}}$ 

(14) $y = 2^{\frac{x}{\ln x}}$ ; 

(15) $y = e^{(1 - \sin x)\frac{1}{2}};$ 

(16) $y = \sin^2\left(\frac{1 - \ln x}{x}\right)$ ; 

(17) $y = \ln (\ln^2 (\ln^3 x)]$ 

(18) $y = \operatorname{tg}[\ln (1 + x^2)]$ ; 

(19) $y = \ln \operatorname{tg}\left(\frac{x}{2} + \frac{\pi}{4}\right)$ ; 

(20) $y = \log_a \frac{1 - \sqrt{x}}{1 + \sqrt{x}};$ 

(21) $y = \frac{1}{2\sqrt{6}} \ln \frac{x\sqrt{3} - \sqrt{2}}{x\sqrt{3} + \sqrt{2}};$ 

(22) $y = \ln \frac{\sqrt{x^2 + 1} - x}{\sqrt{x^2 + 1} + x}$ . 

3. 设 $f(x)$ 对 $x$ 可导，求 $y_{x}^{\prime}$ 

(1) $y = f(x^2)$ ; (2) $y = f(e^x)e^{f(x)}$ ; 

(3) $y = f\{f[f(x)]\}$ ; 

(4) $y = f(\sin^2 x) + f(\cos^2 x)$ . 

4. 求下列函数的二阶导数：
(1) $y = \sqrt{a^{2} - x^{2}}$ ; (2) $y = 3^{x}$ ;
(3) $y = f(e^{x})$ ; (4) $y = \ln f(x)$ .

5. 求证函数 $y = a\cos \ln x + b\sin \ln x$ 满足方程

$$
x ^ {2} y ^ {\prime \prime} + x y ^ {\prime} + y = 0.
$$

6. 求下列函数的 $n$ 阶导数：

(1) $y = e^{-3x}$ ; (2) $y = \cos^2 x$ ; 

(3) $y = \ln (ax + b)$ ; 

(4) $y = a_{n}x^{n} + a_{n-1}x^{n-1} + \cdots + a_{i}x + a_{0}$ . 

## 三、反函数的导数

前面我们研究了复合函数的求导公式，利用它很容易推出反函数的求导公式。

设函数 $y = y(x)$ 与 $x = x(y)$ 互为反函数， $y(x)$ 的导数存在且 $y_x' \neq 0$ ，同时反函数 $x(y)$ 在相应的点 $y$ 处连续。由 $x(y)$ 是 $y$ 的函数，而 $y$ 又是 $x$ 的函数，因此， $x[y(x)]$ 是 $x$ 的复合函数，因为

$$
\boldsymbol {x} [ y (\boldsymbol {x}) ] = \boldsymbol {x}
$$

两边对 $x$ 求导数

$$
\{x [ y (x) ] \} _ {x} ^ {\prime} = (x) _ {x} ^ {\prime}
$$

根据复合函数的求导法则，得

$$
x _ {y} \cdot y _ {x} = 1
$$

所以

$$
x _ {y} ^ {\prime} = \frac {1}{y _ {x} ^ {\prime}}
$$

即反函数的导数等于原函数的导数的倒数，从导数的几何意义来看，以上公式的正确性也是很明显的。在平面直角坐标系中作出 $y = y(x)$ 的图象，它也是 $x = x(y)$ 的图象。 $y_x'$ 表示曲线上的点 $P$ 的切线对 $x$ 轴的倾斜角 $\alpha$ 的正切，即

$$
y _ {x} ^ {\prime} = \operatorname{tg} \alpha
$$

而 $x_{y}^{\prime}$ 表示同一切线对 $y$ 轴的倾斜角 $\beta$ 的正切。（对于 $x = x(y)$ 来说， $y$ 是自变量）即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/e03a94bf082c9c20b21bfeda8a476cbdf1938a46b4f7aaae6b530f7d186f9ab8.jpg)



图3-1


$$
w _ {y} ^ {\prime} = \operatorname{tg} \beta
$$

从图3-1可知

$$
\mathrm{tg} \alpha = \mathrm{ctg} \beta = \frac {1}{\mathrm{tg} \beta}
$$

即

$$
y _ {x} ^ {\prime} = \frac {1}{x _ {y} ^ {\prime}}
$$

例1 求 $y = \operatorname{arc} \sin x$ 的导数.

解 $y = \arcsin x(|x| < 1)$ 是函数 $x = \sin y\left(|y| \leqslant \frac{\pi}{2}\right)$ 的反函数。

因为

$$
\boldsymbol {x} _ {y} ^ {\prime} = (\sin y) ^ {\prime} = \cos y > 0
$$

根据反函数的求导法则，有

$$
y _ {x} ^ {\prime} = \frac {1}{x _ {y} ^ {\prime}} = \frac {1}{(\sin y) ^ {\prime}} = \frac {1}{\cos y}
$$

但 $\cos y = \sqrt{1 - \sin^2y} = \sqrt{1 - x^2}$ （因 $\cos y > 0$ ，根号前取正号）

所以

$$
y _ {c} ^ {\prime} = \frac {1}{\sqrt {1 - x ^ {2}}}
$$

同法可得

$$
(\operatorname{arc} \cos x) ^ {\prime} = - \frac {1}{\sqrt {1 - x ^ {2}}}
$$

$$
(\operatorname{arctg} x) ^ {\prime} = \frac {1}{1 + x ^ {2}}
$$

$$
(\operatorname{arc} \operatorname{ctg} x) ^ {\prime} = - \frac {1}{1 + x ^ {2}}
$$

例2 求下列函数的导数

(1) $y = \arcsin \left( \operatorname{tg} \frac{a - x}{a + x} \right)$ ; (2) $y = \ln \arccos \frac{1}{\sqrt{x}}$ . 

$$
\begin{array}{r l} \text {解} & (1) y ^ {\prime} = \frac {1}{\sqrt {1 - \operatorname{tg} ^ {2} \left(\frac {a - x}{a + x}\right)}} \cdot \sec^ {2} \frac {a - x}{a + x} \times \\ & \quad \times \frac {- (a + x) - (a - x)}{(a + x) ^ {2}} \\ & = \frac {\cos \frac {a - x}{a + x}}{\sqrt {\cos \frac {2 (a - x)}{a + x}}} \cdot \frac {1}{\cos^ {2} \frac {a - x}{a + x}} \cdot \frac {- 2 a}{(a + x) ^ {2}} \\ & = - \frac {2 a}{(a + x) ^ {2} \cos \frac {a - x}{a + x} \sqrt {\cos \frac {2 (a - x)}{a + x}}} \\ & (2) y ^ {\prime} = \frac {1}{\arccos \frac {1}{\sqrt {x}}} \cdot \frac {1}{\sqrt {1 - x ^ {- 1}}} \cdot \frac {- 1}{2 x \sqrt {x}} \end{array}
$$

$$
= \frac {1}{2 x \sqrt {x - 1} \arccos \frac {1}{\sqrt {x}}}
$$

例3 求下列函数的导数，

(1) $y = \arcsin (3x - 4x^3)$ ; (2) $y = \operatorname{arctg} \frac{1 - x}{1 + x}$ . 

解 (1) $\because \arcsin (3x - 4x^3) = 3\arcsin x$ 

$$
\therefore y ^ {\prime} = 3 (\arcsin x) ^ {\prime} = \frac {3}{\sqrt {1 - x ^ {2}}}
$$

(2) $\because \operatorname{arctg} \frac{1 + x}{1 - x} = \operatorname{arctg} x + \operatorname{arctg} 1$ 

$$
\therefore y ^ {\prime} = (\operatorname{arctg} x) ^ {\prime} = \frac {1}{1 + x ^ {2}}
$$

例4 求函数 $y = \arcsin (1 - \sqrt[3]{1 - x})$ 在点 $x = 0$ 的导数。

解 由 $y = \arcsin (1 - \sqrt[3]{1 - x})$ 可知，当 $x = 0$ 时， $y = 0$ .

$$
\because \quad \sin y = 1 - \sqrt [ 3 ]{1 - x}, \quad a = 1 - (1 - \sin y) ^ {3},
$$

$$
\begin{array}{r l} \therefore & x _ {y} ^ {\prime} = [ 1 - (1 - \sin y) ^ {3} ] ^ {\prime} \\ & = - 3 (1 - \sin y) ^ {2} \cdot (1 - \sin y) ^ {\prime} \\ & = 3 \cos y (1 - \sin y) ^ {2} \end{array}
$$

由反函数的求导法则，得

$$
y _ {x} ^ {\prime} = \frac {1}{x _ {y} ^ {\prime}} = \frac {1}{3 \cos y (1 - \sin y) ^ {2}}
$$

将 $y = 0$ 代入上式，有

$$
y ^ {\prime} \mid_ {x = 0} = \frac {1}{3}
$$

本题也可直接运用反正弦函数求导公式，求出其解。

例5 对于 $x^{2}$ 求 $\lg x$ 的导数（以 $x^{2}$ 为自变量求导数）

解 设 $t = x^2$ ，问题是求 $y = \lg x$ 对于 $t$ 的导数，将 $x$ 看作 $t$ 的函数，根据复合函数求导法则：

$$
y _ {i} ^ {\prime} = y _ {j} ^ {\prime} \cdot x _ {i} ^ {\prime}
$$

$$
\because t _ {x} ^ {\prime} = 2 x, \quad \therefore x _ {i} ^ {\prime} = \frac {1}{2 x}
$$

又

$$
y _ {c} = \frac {\lg e}{x}
$$

所以

$$
y _ {i} ^ {\prime} = \frac {\lg e}{x} \cdot \frac {1}{2 x} = \frac {\lg e}{2 x ^ {2}}
$$

## 练习三

1. 求下列函数的导数：

(1) $y = \arcsin \frac{1}{x};$ 

(2) $y = \operatorname{arccot} \sqrt{x}$ ; 

(3) $y = \arccos \sqrt{1 - x^2}$ ; 

(4) $y = \operatorname{arctg}\sqrt{\frac{1 - x}{1 + x}}$ ; 

(5) $y = \arcsin (\sqrt{\sin x})$ ; 

(6) $y = \arccos (\cos^2 x)$ ; 

(7) $y = \arcsin (\sin x \cos x)$ , 

(8) $y = \operatorname{arctg}(\log_2 5x)$ ; 

(9) $y = \operatorname{arctg}(\ln x) + \ln (\operatorname{arctg}x)$ ; 

(10) $y = \frac{x}{2}\sqrt{a^2 - x^2} + \frac{a^2}{2}\arcsin \frac{x}{a};$ 

(11) $y = e^{x}\sqrt{1 - e^{2x}} + \arcsin e^{x}$ 

(12) $y = \frac{2}{\sqrt{a^2 - b^2}} \operatorname{arctg}\left(\sqrt{\frac{a - b}{a + b}} \operatorname{tg} \frac{x}{2}\right);$ 

$$
y = (\operatorname{arc} \cos x) ^ {2} \left[ \ln^ {2} (\operatorname{arc} \cos x) - \ln (\operatorname{arc} \cos x) + \frac {1}{2} \right], \tag {13}
$$

(14) $y = \frac{e^{-x^2}\arcsin(e^{-x})^2}{\sqrt{1 - e^{-2x^2}}} + \frac{1}{2} \ln (1 - e^{-2x^2})$ . 

2. 求导数：

$$
\left(\operatorname{arc} \cos \frac {1 - x ^ {2}}{1 + x ^ {2}}\right) ^ {\prime}, \tag {1}
$$

$$
\left(\frac {1}{2} \operatorname{arctg} \frac {2 x}{1 - x ^ {2}}\right) ^ {\prime}, \tag {2}
$$

$$
\left(\operatorname{arctg} \frac {\sqrt {1 + x ^ {2}} - 1}{x}\right) ^ {\prime}; \tag {3}
$$

(4) $(\operatorname{arctg}(\operatorname{arctg}x))'$ . 

3. 试证当 $y = \sin (\operatorname{narc} \sin x)$ 时，下式成立

$$
(1 - x ^ {2}) y ^ {\prime \prime} - x y ^ {\prime} + n ^ {2} y = 0
$$

4. 对于 $\sqrt{1 - x^2}$ ，求 $\frac{\sqrt{1 + x^2} + \sqrt{1 - x^2}}{\sqrt{1 + x^2} - \sqrt{1 - x^2}}$ 的导数。

## 四、对数求导法

有些函数求导，如果先取对数，再求导数，往往可使运算简化。

例1 求 $y = \frac{x(2 + 1)}{\sqrt{1 - x^2}}$ 的导数。

解 这个函数是由乘、除、开方等运算组成的，直接求导比较复杂，如果两边取对数，求导数就比较简单了。

将原式两边取对数

$$
\ln y = \ln \frac {x (x ^ {2} + 1)}{\sqrt {1 - x ^ {2}}}
$$

根据对数的性质，上式可化为

$$
\ln y = \ln x + \ln (x ^ {2} + 1) - \frac {1}{2} \ln (1 - x ^ {2})
$$

左边 $\ln y$ 是 $y$ 的函数， $y$ 又是 $x$ 的函数，按复合函数求导法则两边对 $x$ 求导数得

$$
\begin{array}{r l} (\ln y) _ {x} ^ {\prime} & = [ \ln x + \ln (x ^ {2} + 1) - \frac {1}{2} \ln (1 - x ^ {2}) ] _ {x} ^ {\prime} \\ (\ln y) _ {y} ^ {\prime} \cdot y _ {x} ^ {\prime} & = \frac {1}{x} + \frac {2 x}{x ^ {2} + 1} + \frac {x}{1 - x ^ {2}} \\ \frac {1}{y} y _ {x} ^ {\prime} & = \frac {1 + 3 x ^ {2} - 2 x ^ {4}}{x (x ^ {2} + 1) (1 - x ^ {2})} \end{array}
$$

所以

$$
y _ {x} ^ {\prime} = y \cdot \frac {1 + 3 x ^ {2} - 2 x ^ {4}}{x (x ^ {2} + 1) (1 - x ^ {2})}
$$

$$
\begin{array}{l} = \frac {x (x ^ {2} + 1)}{\sqrt {1 - x ^ {2}}} \cdot \frac {1 + 3 x ^ {2} - 2 x ^ {4}}{x (x ^ {2} + 1) (1 - x ^ {2})} \\ = \frac {1 + 3 x ^ {2} - 2 x ^ {4}}{\sqrt {(1 - x ^ {2}) ^ {3}}} \end{array}
$$

这种两边先取对数, 再求导数的方法, 叫做对数求导法. 用对数求导法, 能将积、商、幂等运算化为低一级的和、差运算, 因此对数求导法对于由多个式子的积、商、幂、方根组成的函数的求导显出一定的优越性. 细心的读者可能会发现, 题中的函数值可能是负数, 两边取对数不一定有意义, 如要两边取对数, 则可能会改变函数的定义域, 因此不能把原来的函数和取对数以后的函数看作是相同的. 这样用对数求导法求出的导数是否就是原来函数的导数呢? 在运用对数求导法时, 应首先把式子两边取绝对值, 然后两边取对数再求导.

我们知道， $y=\ln x(x>0)$ ， $y'=\frac{1}{x}(x>0)$ 。对于函数

$$
y = \ln | x | (x \neq 0)
$$

当 $x > 0$ 时， $y = \ln x, y' = \frac{1}{x}$ 

当 $x < 0$ 时， $y = \ln (-x)$ ， $y' = \frac{(-x)^t}{-x} = \frac{1}{x}$ 

故对于 $x \neq 0$ ， $(\ln |x|)' = \frac{1}{x}$ 恒成立。

根据上式有

$$
(\ln f (x)) ^ {\prime} = \frac {f ^ {\prime} (x)}{f (x)} (f (x) > 0)
$$

$$
(\ln | f (x) |) ^ {\prime} = \frac {f ^ {\prime} (x)}{f (x)} (f (x) \neq 0)\tag{1}
$$

因此，对于函数

$$
y = f (x)\tag{2}
$$

两边取对数：

$$
\ln y = \ln | f (x) |\tag{3}
$$

显然并没有改变(2)式函数的定义域，由(1)式可以看出，求 $\ln y = \ln f(x)$ 的导数 $y'$ 与(3)式的导数有相同的结果。因此我们在对数求导法中，对式子两边取对数时，把式子两边取绝对值这一步骤省略了。

例 2 求下列函数的导数；

(1) $y = \frac{(1 + x)^2}{(2 + x)^3 (3 + x)^4}$ ; 

$$
y = \sqrt [ 3 ]{\frac {x (x ^ {2} + 1)}{(x ^ {2} - 1) ^ {2}}}; \tag {2}
$$

(3) $y = (x^{2} + 4)^{\frac{1}{2}}\sin^{2}x \cdot 2^{x};$ 

$$
y = \sqrt [ 3 ]{x ^ {2}} \frac {1 - x}{1 + x ^ {2}} \cdot \sin^ {3} x \cos^ {2} x. \tag {4}
$$

解 (1)两边取对数

$$
\ln y = 2 \ln (1 + x) - 3 \ln (2 + x) - 4 (3 + x)
$$

两边对 $x$ 求导数，得

$$
\frac {y ^ {\prime}}{y} = \frac {2}{1 + x} - \frac {3}{2 + x} - \frac {4}{3 + x}
$$

$$
\therefore y ^ {\prime} = \frac {(1 + x) ^ {2}}{(2 + x) ^ {3} (3 + x) ^ {4}} \left(\frac {2}{1 + x} - \frac {3}{2 + x} - \frac {4}{3 + x}\right)
$$

(2) 两边取对数

$$
\ln y = \frac {1}{3} [ \ln x + \ln (x ^ {2} + 1) - 2 \ln (x ^ {2} - 1) ]
$$

两边对 $x$ 求导数，得

$$
\frac {y ^ {\prime}}{y} = \frac {1}{3} \left[ \frac {1}{x} + \frac {2 x}{x ^ {2} + 1} - \frac {4 x}{x ^ {2} - 1} \right]
$$

$$
\therefore \quad y ^ {\prime} = \frac {1}{3} \sqrt [ 3 ]{\frac {x (x ^ {2} + 1)}{(x ^ {2} - 1) ^ {2}}} \left[ \frac {1}{x} + \frac {2 x}{x ^ {2} + 1} - \frac {4 x}{x ^ {2} - 1} \right]
$$

(3) 两边取对数

$$
\ln y = \frac {1}{2} \ln (x ^ {2} + 4) + 2 \ln \sin x + x \ln 2
$$

两边对 $x$ 求导数，得

$$
\frac {y ^ {\prime}}{y} = \frac {x}{x ^ {2} + 4} + 2 \mathrm{ctg} x + \ln 2
$$

$$
\therefore y ^ {\prime} = (x ^ {2} + 4) ^ {\frac {1}{2}} \cdot \sin^ {2} x \cdot 2 ^ {x} \left(\frac {x}{x ^ {2} + 4} + 2 \operatorname{ctg} x + \ln 2\right)
$$

(4) 两边取对数

$$
\begin{array}{r l} x \ln y & = \frac {2}{3} \ln x + \ln (1 - x) - \ln (1 + x ^ {2}) + \\ & + 3 \ln \sin x + 2 \ln \cos x \end{array}
$$

两边对 $x$ 求导数，得

$$
\frac {y ^ {\prime}}{y} = \frac {2}{3 x} - \frac {1}{1 - x} - \frac {2 x}{1 + x ^ {2}} + 3 \mathrm{ctg} x - 2 \mathrm{tg} x
$$

$$
\begin{array}{r l} \therefore y ^ {\prime} & = \sqrt [ 3 ]{x ^ {2}} \cdot \frac {1 - x}{1 + x ^ {2}} \cdot \sin^ {3} x \cos^ {2} x \left(\frac {2}{3 x} - \frac {1}{1 - x} \right. \\ & \left. - \frac {2 x}{1 + x ^ {2}} + 3 \mathrm{ctg} x - 2 \mathrm{tg} x\right) \end{array}
$$

对数求导法是一种运算技巧，常用于函数是若干个因式连乘积的情形。对数求导法求导的步骤是：第一，两边取对数；第二，两边对 x 求导；第三，两边乘以 $y(x)$ ，即得 $y'_{x}$ 。

例3 求函数 $y = x^{x}$ 的导数。

这个函数既不是幂函数，又不是指数函数，所以它的导数，既不是 $x \cdot x^{x-1}$ ，也不是 $x^x \ln x$ 。这个函数属于 $y = u(x)^{y(x)}$ 形式的函数，称为幂指函数。求幂指函数的导数，用对数求导法也是很方便的。

解 两边取对数，得

$$
\ln y = \ln x ^ {x} = x \ln x
$$

两边对 $x$ 求导数，得

$$
\frac {y ^ {\prime}}{y} = \ln x + 1
$$

$$
y ^ {\prime} = x ^ {x} (\ln x + 1)
$$

一般地，对幂指函数 $y = u(x)^{v(x)}$ 两边取对数

$$
\ln y = v \ln u
$$

两边对 x 求导数，得

$$
\frac {1}{y} y ^ {\prime} = v ^ {\prime} \ln u + v \cdot \frac {u ^ {\prime}}{u}
$$

$$
y ^ {\prime} = u ^ {v} \left(v ^ {\prime}, n u + v \frac {u b ^ {\prime}}{u}\right)
$$

即

$$
y ^ {\prime} = (u ^ {v}) ^ {\prime} = u ^ {v} \cdot \ln u \cdot v ^ {\prime} + v \cdot u ^ {v - 1} \cdot u ^ {\prime}
$$

这就是求幂指函数导数的一般公式。在这里，如果 u 是常数，y 就是指数函数。 $u' = 0$ ，公式变为

$$
y ^ {\prime} = u ^ {v} \ln u \cdot v ^ {\prime}
$$

这恰好是指数函数的求导公式，如果 $v$ 是常数， $y$ 就是幂函数， $v' = 0$ ，公式变为

$$
\mathcal {Y} ^ {\prime} = \boldsymbol {v} \cdot \boldsymbol {u} ^ {v - 1} \cdot \boldsymbol {u} ^ {\prime}
$$

恰好是幂函数的求导公式。所以从形式上说，公式

$$
(u ^ {v}) ^ {\prime} = u ^ {v} \ln u \cdot v ^ {\prime} + v u ^ {v - 1} \cdot u ^ {i}
$$

是指数函数与幂函数的导数合并而成的。

例4 求下列函数的导数：

(1) $y = (\sin x)^{\cos x} + (\cos x)^{\sin x};$ 

(2) $y = x^{x^a} + x^{a^x} + a^{x^x}$ . 

这不能直接求导，但是把函数的各项分开，则可直接应用上面的公式来求导数。

解 (1) 设 $p = (\sin x)^{\cos x}$ , 则

$$
\begin{array}{r l} \boldsymbol {p} ^ {\prime} & = (\sin x) ^ {\cos x} \left[ - \sin x \ln (\sin x) + \frac {\cos^ {2} x}{\sin x} \right] \\ & = (\sin x) ^ {\cos x + 1} [ \operatorname{ctg} ^ {2} x - \ln (\sin x) ] \end{array}
$$

设 $Q = (\cos x)^{\sin x}$ ，则

$$
\begin{array}{r l} Q ^ {\prime} & = (\cos x) ^ {\sin x} \left[ \cos x \ln (\cos x) - \frac {\sin^ {2} x}{\cos x} \right] \\ & = (\cos x) ^ {\sin x} [ \ln (\cos x) - \operatorname{tg} ^ {2} x ] \end{array}
$$

所以

$$
\begin{array}{r l} y ^ {\prime} & = (\sin x) ^ {\cos x} [ \operatorname{ctg} ^ {2} x - \ln (\sin x) ] - (\cos x) ^ {\sin x} [ \operatorname{tg} ^ {2} x \\ & - \ln (\cos x) ] \end{array}
$$

(2) 设 $p = x^{x^a}$ ，则

$$
\begin{array}{r l} p ^ {\prime} & = x ^ {- a} \left(a x ^ {a - 1} \ln x + \frac {x ^ {a}}{x}\right) \\ & = x ^ {a - 1} x ^ {x ^ {2}} (1 + a \ln x) \end{array}
$$

设 $Q = x^{a^{\infty}}$ ，则

$$
\begin{array}{r l} Q ^ {\prime} & = x ^ {a ^ {x}} \left(a ^ {v} \ln a \cdot \ln x + \frac {a ^ {v}}{x}\right) \\ & = a ^ {v} x ^ {a ^ {x}} \left(\frac {1}{x} + \ln a \cdot \ln x\right) \end{array}
$$

设 $R = a^{v^x}$ ，则

$$
\begin{array}{r l} R ^ {t} & = a ^ {c ^ {x}} \cdot \ln a \cdot x ^ {x} (1 + \ln x) \\ & = x ^ {v} \cdot a ^ {c ^ {x}} \ln a (1 + \ln x) \end{array}
$$

所以

$$
\begin{array}{r l} y ^ {\prime} & = x ^ {a - 1} x ^ {x ^ {a}} (1 + a \ln x) + a ^ {v} x ^ {a ^ {x}} \left(\frac {1}{x} + \ln a \cdot \ln x\right) \\ & + x ^ {v} a ^ {v ^ {v}} \ln a (1 + \ln x) \end{array}
$$

上面我们研究了用对数求导法求幂指函数 $y = u(x)^{i(x)}$ 的导数的方法，并推出了求导公式。我们也可以将幂指函数表示为指数函数与对数函数的复合函数形式

$$
\mathcal {Y} = u (x) ^ {\nu (x)} = e ^ {\ln u (x) ^ {\nu (x)}} = e ^ {\nu (x) \ln u (x)}
$$

然后用复合函数求导数的“锁链规则”求出其导数。

例5 求下列函数的导数：

(1) $y = x^{\sin x}$ ; (2) $y = \frac{(\ln x)^x}{x^{\ln x}}$ . 

解 (1) 由 $y = x^{\sin x} = e^{\mathrm{i}\alpha x^{\sin x}} = e^{\sin x^{\mathrm{i}\alpha x}}$ 

$$
\begin{array}{r l} \therefore \quad y ^ {i} & = e ^ {\sin x \ln x} \left(\cos x \ln x + \frac {\sin x}{x}\right) \\ & = x ^ {\sin x} \left(\cos x \ln x + \frac {\sin x}{x}\right) \end{array}
$$

(2) 由 $y = \frac{e^{x\ln(\ln x)}}{e^{\ln^{2x}}} = e^{x\ln(\ln x) - \ln^{2x}}$ 

$$
\begin{array}{r l} \therefore y ^ {\prime} & = \frac {(\ln x) ^ {2}}{x ^ {\ln x}} \left[ \ln (\ln x) - \frac {1}{\ln x} - \frac {2 \ln x}{x} \right] \\ & = \frac {(\ln x) ^ {x - 1}}{x ^ {\ln x + 1}} [ x \ln x \ln (\ln x) - 2 \ln^ {2} x + x ] \end{array}
$$

## 练习四

利用对数求导法，求下列函数的导数：

1. $y = (x - 1)\sqrt[3]{(x + 1)^2(x - 2)}$ 

2. $y = x\sqrt{\frac{1 - x}{1 + x}};$ 

3. $y = (x + \sqrt{1 + x^2})^n$ 

4. $y = \sqrt{\frac{(x - 1)(x - 2)}{x - 3}};$ 

5. $y = \sqrt{1 + x^2}\sqrt{1 - x^2};$ 

6. $y = (\ln x)^{\ln x}$ ; 

7. $y = (\operatorname{tg} 2x)^{\operatorname{ctg}\frac{x}{2}}$ ; 

8. $y = x^{2^x} + x^{x^2}$ ; 

9. $y = x^{\mathrm{tg}x} + (\mathrm{tg}x)^{x}$ ; 

10. $y = x + x^x + x^{x}$ 

## 五、复合函数的微分

函数 $y = f(x)$ 的微分就是函数的导数 $f'(x)$ 与自变量的微分 $dx (dx = \Delta x \neq 0)$ 的积，即

$$
d y = f ^ {\prime} (x) d x
$$

这就告诉我们，要求函数 $f(x)$ 的微分 $df(x)$ ，只要求出这函数的导函数 $f'(x)$ ，再乘以自变量的微分就可以了。这样，函数的微分的计算归结为导数的计算。因此，人们把求导数的运算与求微分的运算，统称为微分法。与导数的基本公式和运算法则相应地也可以建立一套微分的基本公式和微分法则。

现在我们来研究复合函数的微分法则。由 $y = y(u), u = u(x)$ 复合而成的复合函数 $y = y[u(x)]$ 的微分是

$$
d y = \{y (u (x) ] \} _ {x} ^ {\prime} d x
$$

根据“锁链规则”，可知

$$
\left\{y [ u (x) ] \right\} _ {x} ^ {\prime} = y ^ {\prime} (u) \cdot u ^ {\prime} (x)
$$

所以

$$
d y = y ^ {\prime} (u) \cdot u ^ {\prime} (x) d x
$$

但对于 $u = u(x)$ 有

$$
d u = v ^ {\prime} (x) d x
$$

所以，复合函数 $y = y[u(x)]$ 的微分又可表示为

$$
d y = y ^ {\prime} (u) d u
$$

这个公式与 $dy = f'(x)dx$ 在形式上完全一样，但在实质上所包含的内容却广泛得多。在 $dy = f'(x)dx$ 中， $x$ 只能是自变量，而在上式中，却可以是自变量 $x$ 的可导函数。因此上式说明，不论 $u$ 是自变量还是中间变量，函数的微分 $dy$ 的形式是完全一样的。微分的这种性质叫做微分形式的不变性。这一性质扩大了微分基本公式的运用范围，给微分的运算带来了方便。导数却不具有这种性质，当 $u$ 是自变量时， $y = y(u)$ 的导数是 $y'(u)$ 而当 $u$ 是中间变量 $[u = u(x)]$ 时，则其导数就变成 $y'(u) \cdot u'(x)$ 了。因此，谈到导数时，我们总要指明是对哪一个变量的导数，而谈到微分，则无需指明是对哪一个变量的微分。

例1 求函数 $y = (a^2 - x^2)^2$ 的微分.

## 解 利用微分定义求

因为

$$
y ^ {\prime} = 2 \left(a _ {x} ^ {2} - x ^ {2}\right) (- 2 x) = - 4 x \left(a ^ {2} - x ^ {2}\right)
$$

所以

$$
d y = y ^ {\prime} d x = - 4 x \left(a ^ {2} - x ^ {2}\right) d x
$$

利用微分形式的不变性求

$$
\begin{array}{r l} d y & = d [ (a ^ {2} - x ^ {2}) ] ^ {2} \\ & = 2 (a ^ {2} - x ^ {2}) d (a ^ {2} - x ^ {2}) \\ & = 2 (a ^ {2} - x ^ {2}) (- 2 a) d x \\ & = - 4 x (a ^ {2} - x ^ {2}) d x \end{array}
$$

利用微分形式的不变性求复合函数的微分，可以不漏，不乱，不易出错。

例2 求下列函数的微分：

(1) $y = \sin^2 (2x + 3);$ (2) $y = 5^{\ln (\operatorname{tg}x)};$ 

(3) $y = \ln \operatorname{arctg} \frac{1}{x};$ (4) $y = e^{-ax}\sin bx.$ 

解 (1) $dy = \partial [\sin^2 (2x + 3)]$ $= 2\sin (2x + 3)d[\sin (2x + 3)]$ $= 2\sin (2x + 3)\cos (2x + 3)d(2x + 3)$ $= 2\sin (4x + 6)dx$ 

$$
\begin{array}{r l} d y & = d \left[ 5 ^ {\ln (\mathrm{tg} x)} \right] \\ & = 5 ^ {\ln (\mathrm{tg} x)} \cdot \ln 5 d [ \ln (\mathrm{tg} x) ] \\ & = 5 ^ {\ln (\mathrm{tg} x)} \ln 5 \cdot \frac {1}{\mathrm{tg} x} d (\mathrm{tg} x) \\ & = 5 ^ {\ln (\mathrm{tg} x)} \ln 5 \cdot \frac {1}{\mathrm{tg} x} \cdot \frac {1}{\cos^ {2} x} d x \\ & = 5 ^ {\ln (\mathrm{tg} x)} \cdot \frac {2 \ln 5}{\sin 2 x} d x \end{array} \tag {2}
$$

$$
\begin{array}{r l} d y & = d \left(\ln \operatorname{arctg} \frac {1}{x}\right) = \frac {d \left(\operatorname{arctg} \frac {1}{x}\right)}{\operatorname{arctg} \frac {1}{x}} \\ & = \frac {\dot {d} \left(\frac {1}{x}\right)}{\left(\operatorname{arctg} \frac {1}{x}\right) \left(1 + \frac {1}{x ^ {2}}\right)} \\ & = \frac {- d x}{\operatorname{arctg} \frac {1}{x} \left(1 + \frac {1}{x ^ {2}}\right) \cdot x ^ {2}} \\ & = - \frac {d x}{(x ^ {2} + 1) \operatorname{arctg} \frac {1}{x}} \end{array} \tag {3}
$$

$$
\begin{array}{r l} d y & = d (e ^ {- a x} \sin b x) \\ & = e ^ {- a x} d (\sin b x) + \sin b x d (e ^ {- a x}) \\ & = e ^ {- a x} \cos b x d (b x) + \sin b x \cdot e ^ {- a x} d (- a x) \\ & = e ^ {- a x} \cos b x \cdot b d x + e ^ {- a x} \sin b x (- a) d x \\ & = e ^ {- a x} (b \cos b x - a \sin b x) d x \end{array}
$$

在公式 $dy = f'(x)dx$ 两边同除以 $dx$ ，可以得到

$$
\frac {d y}{d x} = f ^ {\prime} (x)
$$

这样，函数 $y = f(x)$ 的导数 $f'(x)$ 就等于函数的微分 $dy$ 与自变量的微分 $dx$ 的商，所以导数也叫做微商。在微积分学中，经常用 $\frac{dy}{dx}$ 来表示导数，这种记号明显地指出了函数 $y$ 对什么自变量来求导数，运用起来比 $f'(x)$ 更为方便。对于 $\frac{dy}{dx}$ ，既可以看作微分之比，也可以看成表示导数的整个记号。采取后一种看法时，可以把 $\frac{d}{dx}$ 认为是自变量 $x$ 求导数的记号。 $\frac{dy}{dx}$ 就成为 $y$ 对自变量 $x$ 求导数的记号了。相应地，我们也采用 $\frac{d^2y}{dx^2}$ 表示二阶导数 $f''(x), \cdots$ 用 $\frac{d^n y}{dx^n}$ 来表示 $n$ 阶导数 $f^n(x)$ 。

利用导数是微分之比，因此可以通过微分来求函数的导数。由于微分形式的不变性，微分运算不必区分自变量与因变量，故利用微分来求导数，显得更加灵活。

例3 求下列函数的导数

(1) $y = e^{\operatorname{arctg}\sqrt{x}}$ ; (2) $y = \sqrt{\frac{1 + \sin x}{1 - \sin x}}$ . 

$$
\begin{array}{r l} d y & = e ^ {\operatorname{arctg} \sqrt {x}} d (\operatorname{arctg} \sqrt {x}) \\ & = e ^ {\operatorname{arctg} x \sqrt {x}} \frac {1}{1 + (\sqrt {x}) ^ {2}} d (\sqrt {x}) \end{array}
$$

$$
= e ^ {\operatorname{arctg} \sqrt {x}} \frac {1}{1 + x} \cdot \frac {1}{2 \sqrt {x}} d x
$$

$y' = \frac{dy}{dx} = \frac{1}{2\sqrt{x}(1 + x)} \cdot e^{\operatorname{arctg}\sqrt{x}}.$ 

(2) 两边取对数

$$
\ln y = \ln \sqrt {\frac {1 + \sin x}{1 - \sin x}}
$$

由对数性质可得

$$
2 \ln y = \ln (1 + \sin x) - \ln (1 - \sin x)
$$

两边求微分

$$
\begin{array}{r l} \frac {2 d y}{y} & = \frac {\cos x d x}{1 + \sin x} - \frac {(- \cos x) d x}{1 - \sin x} \\ & = \frac {2 \cos x d x}{1 - \sin^ {2} x} = \frac {2 d x}{\cos x} \end{array}
$$

所以

$$
\frac {d y}{d x} = \frac {y}{\cos x} = \frac {1}{\cos x} \sqrt {\frac {1 + \sin x}{1 - \sin x}}
$$

## 练习五

1. 求下列函数的微分：

(1) $y = (1 + x)^p (1 - x)^q$ ; (2) $y = \frac{x}{\sqrt{a^2 - x^2}}$ , 

(3) $y = (\sin x + \cos x)^n;$ 

(4) $y = \sin (\cos^2 x) \cdot \cos (\sin^2 x)$ ; 

(5) $y = 2^{\cos x}$ ; (6) $y = e^{ax}\cos bx$ ; 

(7) $y = \lg^3 (x^2)$ ; (8) $y = \ln \operatorname{tg} x$ ; 

(9) $y = \ar \cos \frac{1}{x};$ (10) $y = \ar \sin \sqrt{\frac{1 - x}{1 + x}};$ 

2. 设 $u, v$ 是 $x$ 的可导函数，求下列函数的微分：(1) $y = \sqrt{u^2 + v^2}$ ; (2) $y = e^{u + v}$ ; (3) $y = \ln [\sin (u + v)]$ ; (4) $y = \operatorname{arctg} \frac{u}{v}$ ;

## 3. 证明下列各式

(1) 当 $y = f(x)$ , $x = e^t$ 时, $\frac{d^2y}{dt^2} = x^2f''(x) + xf'(x)$ ;

(2) 当 $y = f(x)$ ， $y = \operatorname{tg} t$ 时，

$$
\frac {d ^ {2} y}{d x ^ {2}} = (1 + x ^ {2}) ^ {2} f ^ {\prime \prime} (x) + 2 x (1 + x ^ {2}) f ^ {\prime} (x).
$$

## 六、隐函数的导数

我们知道，表示函数的方法是很多的，而最常用的有三种：解析法(公式表示法)、列表法、图象法。所谓解析法，就是把两个变量之间的函数关系，用一个等式来表示，这个等式叫做函数的解析表达法，简称解析式。如

$$
y = \frac {2}{3} (x - 2); y = \sqrt {r ^ {2} - x ^ {2}}; y = \frac {x ^ {2} - x + 1}{x ^ {2} + x + 1}
$$

等都是因变量 y 能直接表达成自变量 x 的明显表达式 $y = f(x)$ 的函数。

我们把这种能直接表达成明显形式的函数

$$
y = f (x)
$$

叫做 $x$ 的显函数

然而，用解析法表示函数的形式，除了这种方式外，还有一种是函数 $y$ 和自变量 $x$ 的对应关系是由一个方程 $F(x, y) = 0$ 来表示的， $y$ 和 $x$ 的函数关系隐含在这个方程之中。当给定自变量的值之后，只有通过方程（求解）才能确定函数的值。

例1 方程

$$
F (x, y) = 2 x - 3 y - 4 = 0
$$

隐含着

$$
y (x) = \frac {2}{3} (x - 2)
$$

当给定自变量 x 一个值，通过方程就对应变量 y 的一个值，其值是

$$
y = \frac {2}{3} (x - 2)
$$

例2 方程

$$
F (x, y) = x ^ {2} + y ^ {2} - \mathbf {r} ^ {2} = 0
$$

隐含着

$$
y _ {1} (x) = \sqrt {r ^ {2} - x ^ {2}} \text {及} y _ {2} = - \sqrt {r ^ {2} - x ^ {2}}.
$$

当给定自变量 $x(|x| \leqslant r)$ 一个值，通过方程就对应着变量 $y$ 的两个值，其值是：

$$
y _ {1} = \sqrt {r ^ {2} - x ^ {2}} \text {与} y _ {2} = - \sqrt {r ^ {2} - x ^ {2}}
$$

例3 方程

$$
F (x, y) = x y - e ^ {x} + e ^ {y} = 0
$$

当给定自变量 $x(x \geqslant 0)$ 的一个值，通过方程就对应变量 $y$ 的一个值，即这个方程确定了一个函数关系，设为 $y = g(x)$ ，有 $F[x, g(x)] = 0$ 成立。

一般地，没有两个变量 $x$ 、 $y$ ，它们有 $F(x, y) = 0$ 的关系。若存在一个函数 $y = y(x)$ ，在某个区间上，它满足方程 $F(x, y) = 0$ ，即 $F[x, y(x)] \equiv 0$ 。则称函数 $y = y(x)$ 是由方程 $F(x, y) = 0$ 所确定的隐函数。

如在例1中，函数 $y(x) = \frac{2}{3} (x - 2)$ 是方程

$$
F (x, y) = 2 x - 3 y - 4 = 0
$$

所确定的隐函数，因为

$$
F (x, y) = F \left[ x, \frac {2}{3} (x - 2) \right] \equiv 0
$$

在例2中，函数 $y_{1}(x)=\sqrt{r^{2}-x^{2}}$ 与 $y_{2}=-\sqrt{r^{2}-x^{2}}$ 就是方程

$$
F (x, y) = x ^ {2} + y ^ {2} - r ^ {2} = 0
$$

所确定的隐函数，因为

$$
F [ x, y _ {1} (x) ] \equiv 0, F [ x, y _ {2} (x) ] \equiv 0
$$

在例3中，函数 $g(x)$ 是由方程

$$
F (x, y) = x y - e ^ {x} + e ^ {y} = 0 (x \geqslant 0)
$$

所确定的隐函数，因为

$$
F [ x, g (x) ] \equiv 0
$$

由方程 $F(x, y) = 0$ 所定义的隐函数 $y(x)$ 和用等式 $y = f(x)$ 定义的函数不同，由等式 $y = f(x)$ 所定义的函数，给定自变量 $x = x_0$ ，只要把 $x_0$ 代入 $f(x)$ ，立即可以得到对应的函数值 $f(x_0)$ 。而由方程 $F(x, y) = 0$ 所定义的隐函数，将自变量的值 $x_0$ 代入方程 $F(x_0, y) = 0$ 之后，不能立即知道 $y$ 是什么数值，还需要通过方程（求解），才能确定对应的因变量 $y$ 的值。

一个方程也可能不确定任何隐函数，如方程

$$
F (x, y)) = x ^ {2} + y ^ {2} + r ^ {2} = 0 (r \neq 0)
$$

就不确定任何函数，因为，不论给定怎样的 $x$ 值， $y$ 的值均不存在。

在隐函数中，对于自变量的一个值，因变量可以有两个值或多个值和它相对应，在这种情况，称它为多值函数。如在例2中从方程 $x^{2} + y^{2} - r^{2} = 0$ 解出 $y$ 就可得到两个显函数

$$
y _ {1} = (x) = \sqrt {r ^ {2} - x ^ {2}} \text {与} y _ {2} (- x) = - \sqrt {r ^ {2} - x ^ {2}}.
$$

从这里可以看出一个隐函数有时可以包含几个显函数。

一般地，在方程 $F(x, y) = 0$ 中，当 $F(x, y)$ 是 $x$ 与 $y$ 的多次式时，由此而确定的 $x$ 的隐函数 $y(x)$ 一般是多值函数。若方程关于 $y$ 的幂不超过四次，则它总可以表示为含有根式的显函数，在 $y$ 的幂指数高于四时，一般来说， $F(x, y) = 0$ 中的 $y$ 不能用根式解出，仅在个别情况下才有可能表示为含有根式的显函数*。

在很多时候，由方程 $F(x, y) = 0$ 所确定的隐函数根本不可能写成显函数的形式。例3中由方程 $xy - e^x + e^y = 0$ 所确定的隐函数 $g(x)$ 就不能从方程中用初等方法直接解出来表示成 $x$ 的显函数。

下面我们来研究隐函数的微分法。隐函数的微分法就是要直接从方程 $F(x, y) = 0$ 求出它所确定的隐函数 $y(x)$ 的导数的方法。

给定了方程 $F(x, y) = 0$ ， $F(x_{1}y)$ 须具备什么条件，才可以确定是 $y$ 是 $x$ 的隐函数，以及这个函数有无导数，因涉及知识较多。本书不准备讨论。下面我们都是假定 $F(x, y) = 0$ 能确定 $y$ 为 $x$ 的隐函数，而且这个函数有连续的导数。

如何直接从 $F(x, y) = 0$ 求出它所确定的隐函数 $y(x)$ 的导数呢？根据隐函数的定义，由方程所确定的隐函数 $y(x)$ ，将它代入方程，方程就成为 $x$ 的恒等式 $F[x, y(x)] \equiv 0$ 。因此，求隐函数的导数时，就可以不必从方程中解出 $y$ 后求 $y_x'$ ，而只要把方程中的 $y$ 看作 $x$ 的函数，然后在恒等式 $F[x,$ $y(x)]\equiv0$ 的两边对 x 求导数, 就可以求得 $y_{x}^{\prime}$ . 下面我们举例来说明隐函数求导数的方法.

例4 已知 $x^{2} + y^{2} = r^{2}$ , 求 $y_{x}^{\prime}$ .

解 求导数时,没有必要把原式写成 $x^{2} + y^{2} - r^{2} = 0$ 以符合 $F(x, y) = 0$ 的形式,因为反正把 $y$ 看作是 $x$ 的函数后,原式已成了恒等式,就可以在原式两边对 $x$ 逐项求导数.右边是常数,其导数为零.左边第一项求导后得

$$
(x ^ {2}) _ {x} ^ {\prime} = 2 x
$$

对于左边第二项 $y^{2}$ ，应注意， $y^{2}$ 是 y 的函数，而 y 又是由方程 $x^{2} + y^{2} = r^{2}$ 所确定的 x 的隐函数 $y(x)$ ，故 $y^{2}$ 是 x 的复合函数，（y 是中间变量）求导数时，应按复合函数求导的锁链规则进行，这样就有

$$
\left(y ^ {2}\right) _ {x} ^ {\prime} = 2 y \cdot y _ {x} ^ {\prime}
$$

从而得到

$$
2 x + 2 y \cdot y _ {x} ^ {\prime} \equiv 0
$$

解出 $y_{x}^{\prime}$ ，得

$$
y _ {x} ^ {\prime} \equiv - \frac {x}{y} (| x | <   r)
$$

(上式在 $y \neq 0$ 的条件下成立，以后不再一一注明)

在这最后的结果中，仍含有因变量 $y$ 。可能读者认为，在求显函数的导数时，其结果都只含有自变量 $x$ ，没有既有自变量 $x$ 同时又含有因变量 $y$ 本身的。在这一点上，显函数的求导结果与隐函数的求导结果是有区别的。一般地说，在隐函数求导时，我们不能要求所得的结果中仅仅含有自变量，也就是不能要求导函数可以写成 $y = f(x)$ 的形式。因为隐函数本身一般都不能写成显函数 $y = f(\omega)$ 的形式，那我们怎么能够要求它的导函数一定要以显函数的形式出现呢？在求导的结果里含有因变量 $y$ ，在实际应用中并不受多大影响。

计算过程中的恒等号，我们常略写为等号。

例5 已知 $xy - e^x + e^y = 0$ ，求 $y_x'$ .

解 方程两边对 $x$ 求导数

$$
(x y - e ^ {x} + e ^ {y}) _ {x} ^ {\prime} = 0
$$

$$
(x y) _ {x} ^ {\prime} - (e ^ {x}) _ {x} ^ {\prime} + (e ^ {y}) _ {x} ^ {\prime} = 0
$$

第一项 $xy$ 对 $x$ 求导时应注意它是两个函数 $x$ 与 $y$ 的乘积，且 $y$ 是 $x$ 的函数。

$$
(x y) _ {x} ^ {\prime} = x y _ {x} ^ {\prime} + x ^ {\prime} y = x y _ {x} ^ {\prime} + y.
$$

第三项 $l^{y}$ 对 x 求导时应注意它是 x 的复合函数

$$
(e ^ {y}) _ {x} ^ {\prime} = e ^ {y} \cdot y _ {x} ^ {\prime}
$$

从而得到

$$
x y _ {c} ^ {\prime} + y - e ^ {x} + e ^ {y} y _ {c} ^ {\prime} = 0
$$

整理得

$$
(x + e ^ {y}) y _ {x} ^ {\prime} = e ^ {x} - y
$$

$$
y _ {x} ^ {\prime} = \frac {e ^ {x} - y}{x + e ^ {y}}
$$

从此例可以看到，虽然我们根本不能用初等函数表示出 $y$ ，但仍然求出了 $y_x'$ 的表示式。不仅如此，若当 $x$ 和 $y$ 的值（适合方程）已知时，用上式还可以计算 $y_x'$ 的值。如要求 $x = 0$ 时， $y_x'$ 的值。因为 $y_x'$ 的表示式中不仅有 $x$ ，而且还有 $y$ ，因此必须首先求出相应的 $y$ 值，将 $x = 0$ 代入方程 $xy - e^x + e^y = 0$ 可解得 $y = 0$ 。所以

$$
y ^ {\prime} \left| _ {x = 0} = \frac {e ^ {x} - y}{x + e ^ {y}} \right| _ {\substack {x = 0 \\ y = 0}} = 1
$$

例6 求下列隐函数的导数：
(1) $\sqrt{x} + \sqrt{y} = \sqrt{a}$ ; (2) $y^{2}\cos2x = a^{2}\sin3x;$ (3) $x = \sin \frac{y}{x} + e^{2};$ (4) $x^{y} = y^{x}.$ 

解（1）方程两边对 $x$ 求导

$$
\frac {1}{2 \sqrt {x}} + \frac {1}{2 \sqrt {y}} \cdot y ^ {\prime} = 0
$$

$$
\therefore y ^ {\prime} = - \sqrt {\frac {y}{x}}
$$

(2) 方程两边对 x 求导

$$
2 y \cos x \cdot y ^ {\prime} - y ^ {2} \sin x = a ^ {2} \cos 3 x \cdot 3
$$

$$
\therefore \quad y ^ {\prime} = \frac {3 a ^ {2} \cos 3 x + y ^ {2} \sin x}{2 y \cos x}
$$

(3) 方程两边对 x 求导

$$
1 = \cos \frac {y}{x} \cdot \frac {x y ^ {\prime} - y}{x ^ {2}} + 0
$$

$$
\therefore y ^ {\prime} = \frac {y}{x} + \frac {x}{\cos \frac {y}{x}}
$$

(4) 两边取对数

$$
y \cdot \ln x = x \ln y
$$

两边对 $x$ 求导数，得

$$
y ^ {\prime} \cdot \ln x + \frac {y}{x} = \ln y + \frac {x}{y} y ^ {\prime}
$$

$$
\therefore y ^ {\prime} = \frac {\ln y - \frac {y}{x}}{\ln x - \frac {x}{y}} = \frac {x y \ln y - y ^ {2}}{x y \ln x - x ^ {2}}
$$

例 7 求下列隐函数在指定点处的导数：

(1) $x^{2} + 2xy - y^{2} - 2x = 0$ ；在 $x = 0$ 处；

(2) $x^{2}\sin y - \cos y + \cos 2y = 0$ ；在 $y = \frac{\pi}{2}$ 处。

解（1）方程两边对 $x$ 求导数

$$
2 x + 2 y + 2 x y ^ {\prime} - 2 y y ^ {\prime} - 2 = 0
$$

$$
(x - y) y ^ {\prime} = 1 - x - y
$$

$$
y ^ {\prime} = \frac {1 - x - y}{x - y}
$$

由于 $y_x'$ 表达式中既有 $x$ 又有 $y$ ，要求 $y'$ 在 $x = 2$ 的值，应先求出相应的 $y$ 值，将 $x = 2$ 代入

$$
x ^ {2} + 2 x y - y ^ {2} - 2 x = 0
$$

可得

$$
4 y - y ^ {2} = 0
$$

解方程，得

$$
\left\{ \begin{array}{l} y _ {1} = 0 \\ y _ {2} = 4 \end{array} \right.
$$

所以

当 $x = 2, y = 0$ 时 $y' = -\frac{1}{2}$ 

当 $x = 2, y = 4$ 时 $y' = \frac{5}{2}$ 

这里当 $x = 2$ 时， $y'$ 有两个值，这是因为由方程

$$
x ^ {2} + 2 x y - y ^ {2} - 2 y = 0
$$

· 所确定的隐函数 $y(x)$ 是一个多值函数，从

$$
x ^ {2} + 2 x y - y ^ {2} - 2 x = 0
$$

解出 y 可以得到两个显函数的缘故。

$$
y _ {1} (x) = x + \sqrt {2 x (x - 1)} \text {与} y _ {2} = x - \sqrt {2 x (x - 1)}
$$

(2) 方程两边对 x 求导数

$$
\begin{array}{r l} & 2 x \sin y + x ^ {2} \cos \cdot y ^ {\prime} + \sin y \cdot y ^ {\prime} - \sin 2 y \cdot 2 y ^ {\prime} = 0 \\ & (x ^ {2} \cos y + \sin y - 2 \sin 2 y) y ^ {\prime} = - 2 x \sin y \\ & \therefore y ^ {\prime} = \frac {- 2 x \sin y}{x ^ {2} \cos y + \sin y - 2 \sin 2 y} \end{array}
$$

将 $y = \frac{\pi}{2}$ 代入原方程，得

$$
\begin{array}{r l} x ^ {2} \sin \frac {\pi}{2} - \cos \frac {\pi}{2} + \cos \pi & = 0 \\ x ^ {2} & = 1, \\ \therefore x & = \pm 1 \end{array}
$$

所以

当 $x = 1, y = \frac{\pi}{2}$ 时， $y' = \frac{-2 \cdot 1 \cdot \sin \frac{\pi}{2}}{\cos \frac{\pi}{2} + \sin \frac{\pi}{2} - 2 \sin \pi} = -2$ 

当 $x = -1, y = \frac{\pi}{2}$ 时， $y' = \frac{2 \cdot 1 \cdot \sin \frac{\pi}{2}}{\cos \frac{\pi}{2} + \sin \frac{\pi}{2} - 2 \sin \pi} = 2$ 

通过上面几个例题的介绍，可以知道求隐函数的导数的方法是：设由方程 $F(x, y) = 0$ 所确定的隐函数是已知的，求函数 $y$ 关于 $x$ 的导数时，只须对等式 $F(x, y) = 0$ 两边对x 求导数，显然等式右边的导数为零，而左边 $F(x, y)$ 关于 x 求导时，注意将 y 看作是 x 的函数，对于只含 x 的那些项，按通常的方法求导数，对含有 y 以及 y 的函数的项求导数时，则应作为 x 的函数和 x 的复合函数（y 是中间变量）求导数，这样求导数之后，就得到一个含有 x，y， $y_{x}^{\prime}$ 的等式。从这个等式中解出 $y_{x}^{\prime}$ ，即可得出隐函数的导数。

例8 求下列隐函数的微分和导数 $\frac{dy}{dx}$ :

(1) $y^{3} = 3y - 2ax;$ (2) $\ln (x^{2} + y^{2}) = 2\operatorname{arctg}\frac{y}{x}.$ 

解（1）方程两边求微分

$$
3 y ^ {2} d y = 3 d y - 2 a d x
$$

$$
\dot {d} y = \frac {2 a}{3 (1 - y) ^ {2}} d x
$$

$$
\therefore \quad \frac {d y}{d x} = \frac {2 a}{3 (1 - y ^ {2})}
$$

(2) 方程两边求微分

$$
d \left(\ln \left(x ^ {2} + y ^ {2}\right)\right) = d \left(2 \operatorname{arctg} \frac {y}{x}\right)
$$

$$
\frac {d \left(x ^ {2} + y ^ {2}\right)}{x ^ {2} + y ^ {2}} = \frac {2 d \left(\frac {y}{x}\right)}{1 + \frac {y ^ {2}}{x ^ {2}}}
$$

$$
\frac {2 x d x + 2 y d y}{x ^ {2} + y ^ {2}} = \frac {2 (x d y - y d x)}{x ^ {2} + y ^ {2}}
$$

整理得

$$
(x - y) d y = (x + y) d x
$$

$$
d y = \frac {x + y}{x - y} d x
$$

$$
\frac {d y}{d x} = \frac {x + y}{x - y}
$$

由此可见，利用微分形式的不变性求隐函数的微分比较简便。通过求隐函数的微分进而求出隐函数的导数，是我们求导数的重要方法之一。

例9 求证由方程 $xy - \ln y = 0$ 所确定的隐函数 $y(x)$ 满足方程

$$
y ^ {2} + (x y - 1) \frac {d y}{d x} = 0
$$

证 对 $xy - \ln y = 0$ 两边求微分

$$
d (x y) - d (\ln y) = 0
$$

$$
y d x + x d y - \frac {1}{y} d y = 0
$$

$$
y ^ {2} d x + x y d y - d y = 0
$$

两边同除以 $dx$ ，得

$$
y ^ {2} + x y \frac {d y}{d x} - \frac {d y}{d x} = 0
$$

即

$$
y ^ {2} + (x y - 1) \frac {d y}{d x} = 0
$$

例10 求下列隐函数的二阶导数：

(1) $\operatorname{arctg} y = x + y$ ; 

$$
\frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} = 1 \tag {2}
$$

解（1）方程两边对 $x$ 求导数

$$
(\operatorname{arctg} y) _ {x} ^ {\prime} = (x + y) _ {x} ^ {\prime}
$$

$$
\frac {y ^ {\prime}}{1 + y ^ {2}} = 1 + y ^ {\prime}
$$

$$
y ^ {\prime} = - \frac {1 + y ^ {2}}{y ^ {2}}
$$

两边再对 $\pmb{x}$ 求导数，得

$$
y ^ {\prime \prime} = \left(- \frac {1 + y ^ {2}}{y ^ {2}}\right) ^ {\prime} = - \frac {2 y ^ {3} y ^ {\prime} - 2 y y ^ {\prime} (1 + y ^ {2})}{y ^ {4}}
$$

即

$$
y ^ {\prime \prime} = \frac {2 y y ^ {\prime}}{y ^ {4}}.
$$

将 $y' = -\frac{1 + y^2}{y^2}$ 代入，即得

$$
y ^ {\prime \prime} = \frac {2 y}{y ^ {4}} \cdot \left(- \frac {1 + y ^ {2}}{y ^ {2}}\right) = - \frac {2 (1 + y ^ {2})}{y ^ {5}}
$$

此题我们也可以直接对已知方程求两次导数，分别得

$$
\frac {y ^ {\prime}}{1 + y ^ {2}} = 1 + y ^ {\prime}
$$

$$
\frac {y ^ {\prime \prime} (1 + y ^ {2}) - 2 y y ^ {\prime} \cdot y ^ {\prime}}{(1 + y ^ {2}) ^ {2}} = y ^ {\prime \prime}
$$

消去其中的 $y'$ ，即可求得

$$
y ^ {\prime \prime} = - \frac {2 (1 + y ^ {2})}{y ^ {5}}
$$

由此可见，求由方程 $F(x, y) = 0$ 所确定的隐函数 $y(x)$ 的二阶导数 $y''$ ，需将方程对 $x$ 求二次导数，每次求导必须记住 $y$ 和 $y'$ 都是 $x$ 的函数。最后从所得的两个等式中消去 $y'$ 而解出 $y''$ 来，这便是所求的导数。此方法可推广到求隐函数的 $n$ 阶导数。

(2) 方程两边微分

$$
d \left(\frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}}\right) = d (1)
$$

$$
\frac {2 x}{a ^ {2}} d x + \frac {2 y}{b ^ {2}} d y = 0
$$

$$
\frac {d y}{d x} = - \frac {b ^ {2} x}{a ^ {2} y}
$$

即

$$
y ^ {\prime} = - \frac {b ^ {2} x}{a ^ {2} y}
$$

两边再求微分

$$
d y ^ {\prime} = d \left(- \frac {b ^ {2} x}{a ^ {2} y}\right)
$$

$$
d y ^ {\prime} = - \frac {b ^ {2}}{a ^ {2}} \cdot \frac {y d x - x d y}{y ^ {2}}
$$

两边同除以 $dx$ ，得

$$
\frac {d y ^ {\prime}}{d x} = - \frac {b ^ {2}}{a ^ {2}} \cdot \frac {y - x \frac {d y}{d x}}{y ^ {2}}
$$

将 $\frac{dy}{dx} = -\frac{b^2x}{a^2y}$ 及 $b^{2}x^{2} + a^{2}y^{2} = a^{2}b^{2}$ 代入上式，得

$$
\begin{array}{r l} \frac {d ^ {2} y}{d x ^ {2}} & = \frac {d y ^ {\prime}}{d x} = - \frac {b ^ {2}}{a ^ {2}} \cdot \frac {y - x \left(- \frac {b ^ {2} x}{a ^ {2} y}\right)}{y ^ {2}} \\ & = - \frac {b ^ {2} (b ^ {2} x ^ {2} + a ^ {2} y ^ {2})}{a ^ {4} b ^ {4}} \\ & = - \frac {b ^ {4}}{a ^ {2} y ^ {3}} \end{array}
$$

在几何上，函数 $y = f(x)$ 在点 $x_0$ 的导数 $f'(x_0)$ ，就表示曲线 $y = f(x)$ 在点 $x_0$ 处的切线的斜率，即

$$
\operatorname{tg} \alpha = f ^ {\prime} (x _ {0})
$$

其中 $\alpha$ 为过 $(x_{0}, y_{0})$ 的切线的倾斜角.

根据解析几何可知，曲线 $y = f(x)$ 过点 $(x_0, y_0)$ 的切线方程为

$$
y - y _ {0} = f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right)
$$

其法线方程为

$$
y - y _ {0} = - \frac {1}{f ^ {\prime} (x _ {0})} (x - x _ {0})
$$

若曲线不是由显函数 $y = f(x)$ 的形式给出，而是由方程 $F(x, y) = 0$ 所确定的隐函数的形式给出，则求曲线 $F(x, y) = 0$ 上一点的切线或法线时，需用求隐函数导数的方法来解决。

例11 求曲线 $(5y + 2)^{3} = (2x + 1)^{5}$ 在点 $\left(0, -\frac{1}{5}\right)$ 处的切线和法线的方程。

解 先求曲线在点 $\left(0, -\frac{1}{5}\right)$ 处的切线的斜率 $y'\bigg|_{\substack{x = 0 \\ y = -\frac{1}{5}}}$ . 本题虽然可从方程中解出 $y$ ，但用隐函数求导数的方法较为方便。

方程两边对 $x$ 求导，得

$$
3 (5 y + 2) ^ {2} \cdot 5 y ^ {\prime} = 5 (2 x + 1) ^ {4} \cdot 2
$$

$k_{\mathrm{eff}}$ 

$$
y ^ {\prime} = \frac {2 (2 x + 1) ^ {4}}{3 (5 y + 2) ^ {2}}
$$

因此过点 $\left(0, -\frac{1}{5}\right)$ 的切线的斜率为

$$
\left. y ^ {\prime} \right| _ {x = 0 \atop y = - \frac {1}{5}} = \frac {2 (2 x + 1) ^ {4}}{3 (5 y + 2) ^ {2}} \Bigg | _ {x = 0 \atop y = - \frac {1}{5}} = \frac {2}{3}
$$

所以

切线方程为

$$
y + \frac {1}{5} = \frac {2}{3} x
$$

即

$$
1 0 x - 1 5 y - 3 = 0
$$

法线方程为

$$
y + \frac {1}{5} = - \frac {3}{2} x
$$

即

$$
1 5 x + 1 0 y + 2 = 0
$$

例12 证明过二次曲线

$$
A x ^ {2} + 2 B x y + c y ^ {2} + 2 D x + 2 E y + F = 0
$$

上任一点 $(x_0, y_0)$ 的切线方程为

$$
\begin{array}{r l} & A x _ {0} x + B (x _ {0} y + y _ {0} x) + c y _ {0} y + D (x _ {0} + x) + \\ & + E (y _ {0} + y) + F = 0 \end{array}
$$

证 方程

$$
A x ^ {2} + 2 B x y + c y ^ {2} + 2 D x + 2 E y + F = 0
$$

两边对 $\alpha$ 求导数，得

$$
2 A x + 2 B \left(y + x y _ {x} ^ {\prime}\right) + 2 c y y _ {x} ^ {\prime} + 2 D + 2 E y _ {x} ^ {\prime} = 0
$$

$$
(2 B x + 2 c y + 2 E) y _ {x} ^ {\prime} + 2 A x + 2 B y + 2 D = 0
$$

于是

$$
y _ {x} ^ {\prime} = - \frac {2 A x + 2 B y + 2 D}{2 B x + 2 c y + 2 E} = - \frac {A x + B y + D}{B x + c y + E}
$$

所以过点 $(x_0, y_0)$ 的切线斜率为

$$
y ^ {\prime} \left| _ {x - x _ {0}} = - \frac {A x _ {0} + B y _ {0} + D}{B x _ {0} + c y _ {0} + E} \right.
$$

切线方程为

$$
y - y _ {0} = - \frac {A x _ {0} + B y _ {0} + D}{B x _ {0} + c y _ {0} + E} (x - x _ {0})
$$

即

$$
\begin{array}{r l} & (B x _ {0} + c y _ {0} + E) y - B x _ {0} y _ {0} - c y _ {0} ^ {2} - E y _ {0} + \\ & \quad + (A x _ {0} + B y _ {0} + D) x - A x _ {0} ^ {2} - B x _ {0} y _ {0} - D x _ {0} = 0 \end{array}
$$

又因为 $(x_0, y_0)$ 在曲线上，因此

$$
A x _ {0} ^ {2} + 2 B x _ {0} y _ {0} + c y _ {0} ^ {2} = - 2 D x _ {0} - 2 E y _ {0} - F
$$

代入上式，即得切线方程

$$
\begin{array}{r l} (A x _ {0} + B y _ {0} + D) x + (B x _ {0} + c y _ {0} + E) y + D x _ {0} + E y _ {0} + F \\ = 0 \end{array}
$$

即

$$
\begin{array}{r l} & A x _ {0} x + B (x _ {0} y + y _ {0} x) + c y y _ {0} + D (x _ {0} + x) + \\ & \quad + E (y _ {0} + y) + F = 0 \end{array}
$$

以上结果表明，求过二次曲线上任一点 $(x_0, y_0)$ 的切线方程，只须将方程中的 $x^2, xy, y^2$ 分别用 $x_0x, \frac{1}{2}(x_0y + y_0x), y_0\dot{y}$ 代替； $x, y$ 分别用 $\frac{1}{2}(x + x_0), \frac{1}{2}(y + y_0)$ 代替，即可得出其切线方程。利用这一点，也有利于我们记忆和直接写出过二次曲线上任一点 $(x_0, y_0)$ 的切线方程。

如过抛物线 $y^{2} = 2px$ 上一点 $(x_0, y_0)$ 的切线方程就是 $yy_0 = p(x + x_0)$ ，过椭圆 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ 上一点 $(x_0, y_0)$ 的切线方程是

$$
\frac {a _ {0} x}{a ^ {2}} + \frac {y _ {0} y}{b ^ {2}} = 1,
$$

过双曲线

$$
\frac {x ^ {2}}{a ^ {2}} - \frac {y ^ {2}}{b ^ {2}} = 1
$$

上任一点 $(x_0, y_0)$ 的切线方程是

$$
\frac {x _ {0} x}{a ^ {2}} - \frac {y _ {0} y}{b ^ {2}} = 1
$$

例13 试证从抛物线 $y^{2} = 2px$ 的焦点向抛物线上一点 $P(x_0, y_0)$ 发射的光线的反射线一定平行于 $x$ 轴。

证 如图 6-1 设有一条光线从抛物线 $y^{2}=2px$ 的焦点 F 发出射向抛物线上任一点 $p(x_{0},y_{0})$ ，过 P 点作抛物线的切线 PT 交 x 轴于 T，过 P 点的法线为 PN，入射线与过 P 点的法线 PN 所成的角 $\theta_{1}$ 叫做入射角，反射线与法线 PN 所成的角 $\theta_{2}$ 叫做反射角。根据光学性质有

$$
\theta_ {1} = \theta_ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/2aadfb96337b8651e90754eb3345583e05053b53300b95fe80c703c5d84c1648.jpg)



图6-1


∴ $\alpha_{1}=\alpha_{2}$ 

根据抛物线的性质，焦点 $F$ 到顶点的距离为 $\frac{p}{2}$ ，所以 $|OF| = \frac{p}{2}$ ，抛物线上任意一点 $P$ 到焦点 $F$ 的距离等于该点到准线的距离，所以

$$
\vert P F \vert = x _ {0} + \frac {p}{2}\tag{①}
$$

因为 TP 是过抛物线 $y^{2}=2px$ 上 P 点的切线，则 TP 的斜率 $K_{TP}=y_{x}^{\prime}$ 

$$
(y ^ {2}) _ {x} ^ {\prime} = (2 p x) _ {x} ^ {\prime}, 2 y y _ {x} ^ {\prime} = 2 p
$$

$$
K _ {T P} = y _ {x} ^ {\prime} \left| _ {y = y _ {0}} = \frac {p}{\mathcal {G} _ {0}} \right.
$$

所以过 $P(x_0, y_0)$ 点的切线方程为

$$
y - y _ {0} = \frac {p}{y _ {0}} (x - x _ {0})
$$

即

$$
y y _ {0} = p (x + x _ {0}) ^ {*}
$$

当 $y = 0$ 时， $x = -x_0$ 

所以 T 点的坐标是 $(-x_{0}, 0)$ 

因此

$$
\left| T F \right| = \left| T O \right| + \left| O F \right| = x _ {0} + \frac {\mathcal {P}}{2}\tag{②}
$$

由①与②式有

$$
\vert P F \vert = \vert T F \vert
$$

所以

$$
\angle P T F = \alpha_ {1}, \text { 即 } \angle P T F = \angle \alpha_ {2}
$$

故

$$
P L / / O X.
$$

这就是抛物线的光学性质,它在技术上有着广泛的应用,如果把光源放在抛物镜的焦点F处,根据以上的性质,射出的光线经过抛物镜的反射,变成平行光线,探照灯和汽车前灯等就是利用这个光学性质,把它们的反光曲面做成抛物镜面,使光线集中向一个方向射出去,这样,光效高,射程远。

## 练习六

1. 求下列隐函数的导数 $y_{x}$ :

(1) $x^{2} + 3xy + 4y^{2} = a^{2}$ ; (2) $y^{3} = \frac{x - y}{x + y}$ ; 

(3) $xy = e^{x + y};$ 

(4) $y^{x} = e^{xy};$ 

(5) $x = y + \operatorname{arctg} y;$ 

(6) $x = \cos (x^2 + y)$ ; 

(7) $x\cos y = \sin (x + y)$ ; 

(8) $e^{xy} + y\ln x = \cos 2x.$ 

2. 求下列隐函数在指定点处的导数：

(1) $ye^{x} + \ln y = 1$ ，在 $x = 0$ ， $y = 1$ 处；

(2) $y = \cos x + \frac{1}{2}\sin y$ ，在 $x = \frac{\pi}{2}$ ， $y = 0$ 处；

(3) $x \ln y - y \ln x = 1$ ，在 $x = 1$ 处；

(4) $e^{xy} + \sin (x^2 y) = y^2$ ，在 $x = 0$ 处.

3. 求下列隐函数的二阶导数：

(1) $ax^2 + bxy + cy^2 = 1$ ; (2) $y = 1 + xe^y$ ; 

(3) $xy + e^y = 0$ ; (4) $\ln \sqrt{x^2 + y^2} = \operatorname{arctg}\frac{y}{x}$ . 

4. 设 $x^{y} = y^{x}$ , $(x > 0, y > 0)$ 试求 $\frac{dy}{dx}\bigg|_{x=1}$ ; $\frac{d^2y}{dx^2}\bigg|_{x=1}$ .

5. 已知 $e^{xy} = a^x b^y$ ，求证 $(y - \ln a)y'' - 2(y')^2 = 0$ 。

6. 求下列各曲线的切线方程，已知切线经过曲线上的 P 点
(1) $y^{3} + y^{2} = 2x, P(1, 1)$ ;
(2) $x^{\frac{2}{3}} + y^{\frac{3}{2}} = 16, P(4, 4)$ ;
(3) $ey - xy = e; P(0, 1);$ (4) $\sin x + \cos y - \frac{3}{2} = 0, P\left(\frac{\pi}{2}, \frac{\pi}{3}\right).$ 

7. 求曲线 $xy + \ln y = 1$ 在 $y = 1$ 对应点处的切线与法线方程.

8. 试求经过原点且为曲线 $x - xy - 5y + 9 = 0$ 的切线方程.

9. 试证圆 $x^{2} + y^{2} - 12x - 6y + 25 = 0$ 与圆 $x^{2} + y^{2} + 2x + y = 10$ 在点(2，1)处相切。

10. 试求双曲线 $x^{2} - y^{2} = 5$ 与椭圆 $\frac{x^2}{18} + \frac{y^2}{8} = 1$ 的交角。（两曲线过公共点的切线的夹角叫做两曲线的交角）

11. 试证抛物线系： $y^{2} = 4a(a - x), (a > 0)$ 和 $y^{2} = 4b(b + x), (b > 0)$ 形成正交网。（就是说任一条抛物线 $y^{2} = 4a(a - x)$ 和任一条抛物线 $y^{2} = 4b(b + x)$ 相交而且交角为直角）

12. 试证从椭圆 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ 的一个焦点向椭圆上一点 $P(x_0, y_0)$ 发射光线的反射线一定经过另一焦点。

13. 试证从双曲线 $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ 的一个焦点向双曲线上一点 $P(x_0, y_0)$ （设 $P$ 与该焦点位于 $y$ 轴的同一侧）射出光线，其光线与从另一焦点向 $P$ 点射出的光线重合。

# 七、参数方程所确定的 函数的导数

在坐标平面上有一曲线,设任一点的坐标 x, y 可以分别表示为另一变量 t 的函数.

$$
\left\{ \begin{array}{l l} x = f (t) \\ y = \varphi (t) \end{array} \right. (a \leqslant t \leqslant b)\tag{①}
$$

如果

(1) 对于 $t$ 的每一个值 $(a \leqslant t \leqslant b)$ ，通过①式所确定的点 $(x, y)$ 都在曲线上；

(2) 对曲线上的任一点的坐标 $(x_0, y_0)$ 都可由 $t$ 的某一个值 $t_0 (a \leqslant t_0 \leqslant b)$ 通过①式得到，即

$$
\left\{ \begin{array}{l} x _ {0} f (t _ {0}) \\ y _ {0} = \varphi (t _ {0}) \end{array} \right.
$$

那么式①称为曲线的参数方程。变量 $t$ 叫做参变数，简称参数。曲线称为参数方程①的图形。

对于参数方程的参数 t 所能取得的每一个数值，从方程①就能确定出相应的 x 值与 y 值，让这样得出的 x 值与 y 值互相对应起来，就确定了变量 x 的值与变量 y 的值间的对应关系，从而就确定了 y 依赖于 x 的函数关系（或 x 依赖于 y 的函数关系，为了叙述上的确定性，我们只谈 y 依赖于 x 的函数关系）。这就是说，因变量 y 与自变量 x 的函数关系，由

参数方程①来确定，我们称这个函数是由参数方程所确定的函数。

以原点为圆心，
r 为半径的圆，我们可以把它表示成参数方程的形式。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/38b3c9d2c6e108a0461c269fe90ecb8533eefdc83655b25ae5702a18e3e8a2bf.jpg)


设 $P$ 是圆上的任一点，它的坐标是 $(x, y)$ ，引半径 $OP$ 

图7-1

x 轴与 OP 的夹角为 t，则有

$$
\begin{array}{l} O A = | O P | \cos t \\ A P = | O P | \cdot \sin t \end{array}
$$

而 $OA = x, AP = y, |OP| = r$ ，故有

$$
\left\{ \begin{array}{l} x = r \cos t \\ y = r \sin t. \end{array} \right. (0 \leqslant t \leqslant 2 \pi)\tag{②}
$$

此式就是这个圆的参数方程，当 $t$ 从0变化到 $2\pi$ 时，对应的点 $(x, y)$ 就可描出如图7-1的图。从函数观点来看，②式建立了 $x$ 与 $y$ 之间的对应关系，它确定了一个函数，如果将②式两方程的两边分别平方，即

$$
x ^ {2} = r ^ {2} \cos^ {2} t, y ^ {2} = r ^ {2} \sin^ {2} t
$$

然后相加，立即可得出这种函数关系，也就是方程

$$
x ^ {2} + y ^ {2} = r ^ {2}
$$

所确定的隐函数关系。若从上式中解出 $y$ ，就得到两个显函

数

$$
y = \pm \sqrt {r ^ {2} - x ^ {2}}
$$

对于这个例子, 用参数方程②来表示圆, 有时更加方便, 因为容易从它来直接研究 $x, y$ 之间的函数关系。从下面的研究中也将看到没有必要从参数方程中消去 $t$ , 要没有必要从 $x^2 + y^2 = r^2$ 中解出 $y$ 来。一般地, 由参数方程中消去参数 $t$ , 以求得 $x$ , $y$ 间的方程, 有时是很麻烦的, 甚至是不可能的。我们采用参数来确定函数, 自有它便利的地方, 没有消去参数 $t$ 的必要。

对于由参数方程①所确定的函数，也可以这样来理解，设由 $x = f(t)$ 所表示 $x$ 依赖于 $t$ 的函数关系具有反函数 $t = f^{-1}(x)$ ，将 $t = f^{-1}(x)$ 代入 $y = \varphi(t)$ 中，则有

$$
y = \varphi (t) = \varphi [ f ^ {- 1} (x) ]
$$

这样 $y$ 就可以看作是由 $y = \varphi(t)$ ，与 $t = f^{-1}(x)$ 复合而成的函数。 $t = f^{-1}(x)$ 是中间变量。这种理解方法很重要，一方面它提供了一种从参数方程中消去 $t$ 的方法，另一方面是它指出了由参数方程所表示的函数的具体结构。从而使我们可以利用复合函数的求导法则来求出由参数方程所确定的函数的导数。

直接从参数方程

$$
\left\{ \begin{array}{l l} x = f (t) \\ y = \varphi (t) \end{array} \right. \quad (a \leqslant t \leqslant b)
$$

计算出它所确定的函数的各阶导数（如 $y'$ , $y''$ 等）的方法叫做参数方程所确定的函数的微分法（或求导法）。

若函数 $x = f(t)$ 在 $[a, b]$ 上有连续的反函数 $t = f^{-1}(x)$ .

则

$$
y = \varphi [ f ^ {- 1} (x) ]
$$

设函数 $f(t), \varphi(t)$ 在 $[a, b]$ 上都有导数 $f'(t), \varphi'(t)$ 且 $f'(t) \neq 0$ 。根据复合函数求导的锁链规则有

$$
y _ {x} ^ {\prime} = y _ {i} ^ {\prime} \cdot t _ {x}
$$

由反函数的求导法则可知

$$
t _ {x} ^ {\prime} = \frac {1}{x _ {i} ^ {\prime}}
$$

所以

$$
y _ {x} ^ {\prime} = \frac {y _ {t} ^ {\prime}}{x _ {t} ^ {\prime}} = \frac {\varphi^ {\prime} (t)}{f ^ {\prime} (t)}
$$

这就是说，由参数方程所确定的函数 $y$ 对自变量 $\pmb{x}$ 的导数，等于 $y$ 对参数 $t$ 的导数除以 $\pmb{x}$ 对参数 $t$ 的导数。

上面我们利用复合函数及反函数的求导方法研究了参数方程的微分法，但这样做不如微分运算方便。事实上，我们只须对参数方程①中的两个方程分别微分。

$$
\begin{array}{l} d x = f ^ {\prime} (t) d t \\ d y = \varphi^ {\prime} (t) d t \end{array}
$$

则立即就可以得出

$$
y _ {x} ^ {\prime} = \frac {d y}{d x} = \frac {\varphi^ {\prime} (t) d t}{f ^ {\prime} (t) d t} = \frac {\varphi^ {\prime} (t)}{f ^ {\prime} (t)}
$$

例1 求下列参数方程所确定的函数的导数 $y_x'$ :

(1) $\left\{ \begin{array}{l} x = t^3 - 3t - 9, \\ y = \ln (t + 1); \end{array} \right.$ (2) $\left\{ \begin{array}{l} x = a\cos^3 t, \\ y = a\sin^3 t. \end{array} \right.$ 

解 (1) $x_{t}^{\prime} = 3t^{2} - 3, y_{t}^{\prime} = \frac{1}{t + 1}$ 

$$
y _ {x} ^ {\prime} = \frac {y _ {t} ^ {\prime}}{x _ {t} ^ {\prime}} = \frac {\frac {1}{t + 1}}{3 (t ^ {2} - 1)} = \frac {1}{3 (t ^ {2} - 1) (t + 1)}
$$

$$
x _ {t} ^ {\prime} = - 3 a \cos^ {2} t \sin t, y _ {t} ^ {\prime} = 3 a \sin^ {2} t \cos t \tag {2}
$$

$$
\therefore y _ {x} ^ {\prime} = \frac {y _ {t} ^ {\prime}}{x _ {t} ^ {\prime}} = \frac {3 a \sin^ {2} t \cos t}{- 3 a \cos t \sin t} = - \operatorname{tg} t
$$

在曲线的参数方程①中，当 $t=t_{0}$ 时， $x_{0}=f(t_{0})$ ， $y=\varphi(t_{0})$ 。那么曲线在点 $(x_{0},y_{0})$ 处的切线的斜率是

$$
y _ {y} ^ {\prime} \left\| _ {t = t _ {0}} = \frac {\varphi^ {\prime} (t _ {0})}{f ^ {\prime} (t _ {0})} (f ^ {\prime} (t _ {0}) \neq 0) \right.
$$

则曲线过点 $(x_0, y_0)$ 的切线方程为

$$
y - y _ {0} = \frac {\varphi^ {\prime} (t _ {0})}{f ^ {\prime} (t _ {0})} (x - x _ {0})
$$

或

$$
(x - x _ {0}) \varphi^ {\prime} (t _ {0}) - (y - y _ {0}) f ^ {\prime} (t _ {0}) = 0
$$

法线方程为

$$
y - y _ {0} = - \frac {f ^ {\prime} (t _ {0})}{\varphi^ {\prime} (t _ {0})} (x - x _ {0})
$$

或

$$
(x - x _ {0}) f ^ {\prime} (t _ {0}) + (y - y _ {0}) \varphi^ {\prime} (t _ {0}) = 0
$$

例2 求椭圆 $\left\{ \begin{array}{l} x = a \cos \theta, \\ y = b \sin \theta. \end{array} \right.$ 在 $\theta = \frac{\pi}{4}$ 处的切线方程和法线方程。

解

$$
x _ {0} = a \cos \frac {\pi}{4} = \frac {\sqrt {2}}{2} a, y _ {0} = b \sin \frac {\pi}{4} = \frac {\sqrt {2}}{2} b
$$

又

$$
\boldsymbol {y} _ {x} ^ {\prime} = \frac {y _ {\theta} ^ {\prime}}{x _ {\theta} ^ {\prime}} = \frac {b \cos \theta}{- a \sin \theta} = - \frac {b}{a} \mathrm{ctg} \theta
$$

$$
y _ {x} ^ {\prime} = \left| _ {\theta = \frac {\pi}{4}} = - \frac {b}{a} \operatorname{ctg} \frac {\pi}{4} = - \frac {b}{a} \right.
$$

所以过椭圆上对应于 $\theta = \frac{\pi}{4}$ 的点 $\left(\frac{\sqrt{2}}{2} a, \frac{\sqrt{2}}{2} b\right)$ 的切线方程为

$$
y - \frac {\sqrt {2}}{2} b = - \frac {b}{a} \left(x - \frac {\sqrt {2}}{2} a\right)
$$

即

$$
b x + a y = \sqrt {2} a b.
$$

线法方程为

$$
y - \frac {\sqrt {2}}{2} b = \frac {a}{b} \left(x - \frac {\sqrt {2}}{2} a\right)
$$

即

$$
a x - b y = \frac {\sqrt {2}}{2} (a ^ {2} - b ^ {2})
$$

从以上椭圆的参数方程求出它所确定的函数 $y(x)$ 的导数是

$$
y _ {x} ^ {\prime} = - \frac {b}{a} \mathrm{ctg} \theta
$$

当 $\theta$ 取 $(0,2\pi)$ 间除 $\pi$ 外的值时，这导数便给出椭圆上的点的斜率。而按隐函数 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ 求得的斜率为 $-\frac{b^2x}{a^2y}$ ，需要知道两个坐标才能求得它的数值。如果由显函数求斜率则需要从 $y = \pm \frac{b}{a}\sqrt{a^2 - x^2}$ 求得

$$
y _ {x} ^ {\prime} = \mp \frac {b x}{a \sqrt {a ^ {2} - x ^ {2}}}
$$

的两个式子中选择一个使用，这两种情形都不如参数方程方便.

例3 曲线 $x^{3} + y^{3} - 3axy = 0$ 可以由参数方程

$$
\left\{ \begin{array}{l l} x = \frac {3 a t}{1 + t ^ {3}} \\ y = \frac {3 a t ^ {2}}{1 + t ^ {3}} \end{array} \right. (- \infty <   t <   \infty)
$$

表示，试求当 $t = \frac{1}{2}$ 时，曲线的切线方程。

解 当 $t = \frac{1}{2}$ 时，

$$
x _ {0} = \frac {3 a t _ {0}}{1 + t _ {0}} = \frac {3 a \left(\frac {1}{2}\right)}{1 + \left(\frac {1}{2}\right) ^ {3}} = \frac {4}{3} a
$$

$$
y _ {0} = \frac {3 a t _ {0} ^ {2}}{1 + t _ {0} ^ {3}} = \frac {3 a \left(\frac {1}{2}\right) ^ {2}}{1 + \left(\frac {1}{2}\right) ^ {3}} = \frac {2}{3} a
$$

因为

$$
(1 + t ^ {3}) x = 3 a t
$$

按隐函数的求导法则，得

$$
3 t ^ {2} x + (1 + t ^ {3}) \cdot x _ {t} ^ {\prime} = 3 a
$$

即

$$
x _ {t} ^ {\prime} = \frac {3 a - 3 t ^ {2} x}{1 + t ^ {3}}
$$

因为

$$
(1 + t ^ {3}) y = 3 a t ^ {2}
$$

按隐函数的求导法则，得

$$
3 t ^ {2} y + (1 + t ^ {3}) y _ {t} ^ {\prime} = 6 a t.
$$

即

$$
y _ {t} ^ {\prime} = \frac {6 a t - 3 t ^ {2} y}{1 + t ^ {3}}
$$

因此

$$
y _ {x} ^ {\prime} = \frac {y _ {t} ^ {\prime}}{x _ {t} ^ {\prime}} = \frac {6 a t - 3 t ^ {2} y}{3 a - 3 t ^ {2} x} = \frac {2 a t - t ^ {2} y}{a - t ^ {2} x}
$$

所以

$$
y ^ {\prime} \Big | _ {t = \frac {1}{2}} = \frac {2 a \frac {1}{2} - \left(\frac {1}{2}\right) ^ {2} \frac {2}{3} a}{a - \left(\frac {1}{2}\right) ^ {2} \frac {4}{3} a} = \frac {5}{4}
$$

故当 $t = \frac{1}{2}$ 时，曲线过点 $\left(\frac{4\alpha}{3}, \frac{2\alpha}{3}\right)$ 的切线方程为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/e820f845aa21e48a0cc44a62a67ec410f201a10113267f6394b77eee6a5d66d7.jpg)



图7-2


$$
y - \frac {2 a}{3} = \frac {5}{4} \left(x - \frac {4 a}{3}\right)
$$

即

$$
5 x - 4 y - 4 a = 0
$$

当质点 $P(x, y)$ 在平面上沿曲线轨道运动时，其运动方程可表示为参数方程

$$
\left\{ \begin{array}{l} x = f (t) \\ y = \varphi (t) \end{array} \right.
$$

的形式，这里 t 表示时间， $(x, y)$ 表示在时刻 t 质点所在的位置，我们可根据上述方程求曲线运动的速度(大小及方向)

设点 P 在 x 轴上的射影为 M，在 y 轴上的射影为 N，则当点 P 按以上方程作曲线运动时，点 M 在 x 轴上作直线运动，其运动方程为 $x = f(t)$ 。其运动速度 $v_{x} = f'(t)$ ；点 N 在 y 轴上作直线运动，其运动方程为 $y = \varphi(t)$ ，运动速度为 $v_{y} = \varphi'(t)$ 。而 $v_{x}$ ， $v_{y}$ 即点 P 在时刻 t 的分速度，因此点 P 的运动速度 v 的大小为

$$
\boldsymbol {v} = \sqrt {\overline {{v _ {x} ^ {2} + v _ {y} ^ {2}}}}
$$

设 $v$ 与 $x$ 轴的夹角为 $\alpha$ ，（如图7-3）则

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/71d5361e47191764b3f056cc6b49ed752e6fa738e43e0ab99f80cf594548af15.jpg)



图7-3


$$
\operatorname{tg} \alpha = \frac {v _ {y}}{v _ {x}} = \frac {\varphi^ {\prime} (t)}{f ^ {\prime} (t)} = \frac {d y}{d x} (f ^ {\prime} (t) \neq 0)
$$

由此说明了速度的方向与曲线在点 P 的切线方向一致。

例 4 以初速度 $v_{0}$ ，发射角 $\theta$ 发射炮弹，其运动方程为

$$
\left\{ \begin{array}{l} x = v _ {0} t \cos \theta \\ y = v _ {0} t \sin \theta - \frac {1}{2} g t ^ {2} \end{array} \right.
$$

(t 为参数)

求（1）炮弹在时刻 $t_{0}$ 的速度大小；

(2) 炮弹在时刻 $t_{0}$ 的运动方向；

(3) 炮弹在时刻 $t_{0}$ 的水平方向的加速度和竖直方向加速度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/c5551999dd1c9fa693995f525130d0c2d0c289c584c3eb8683dace2f353a405d.jpg)



图7-4


解（1）先求沿 $x$ 轴方向的分速度 $v_{x} = \frac{dx}{dt}$ 和沿 $y$ 轴方向的分速度 $v_{y} = \frac{dy}{dt}$ .

? 

$$
\begin{array}{r l} & {v _ {x} = \frac {d x}{d t} = v _ {0} \cos \theta} \\ & {v _ {x} (t _ {0}) = v _ {0} \cos \theta} \\ & {v _ {y} = \frac {d y}{d t} = v _ {0} \sin \theta - g t} \\ & {v _ {y} (t _ {0}) = v _ {0} \sin \theta - g t _ {0}} \end{array}
$$

因此

$$
v \left(t _ {0}\right) = \sqrt {v _ {x} ^ {2} + v _ {y} ^ {2}} = \sqrt {\left(v _ {0} \cos \theta\right) ^ {2} + \left(v _ {0} \sin \theta - g t _ {0}\right) ^ {2}}
$$

$$
= \sqrt {v _ {0} ^ {2} - 2 v _ {0} g t _ {0} \sin \theta + (g t _ {0}) ^ {2}}
$$

此即是炮弹在时刻 $t_{0}$ 的速度

(2) 炮弹在时刻 $t_{0}$ 的运动方向, 就是炮弹在时刻 $t_{0}$ 的速度的方向, 它与炮弹运动轨迹在时刻 $t_{0}$ 的切线方向一致.

$$
\begin{array}{r l} \because & y ^ {\prime} = \frac {d y}{d x} = \frac {\left(v _ {0} t \sin \theta - \frac {1}{2} g t ^ {2}\right) ^ {\prime} d t}{(v _ {0} t \cos \theta) ^ {\prime} d t} \\ & = \frac {v _ {0} \sin \theta - g t}{v _ {0} \cos \theta} \end{array}
$$

$$
\therefore \quad y ^ {\prime} \Big | _ {t = t _ {0}} = \frac {v _ {0} \sin \theta - g t _ {0}}{v _ {0} \cos \theta}
$$

即

$$
\operatorname{tg} \alpha = \operatorname{tg} \theta - \frac {g t _ {0}}{v _ {0} \cos \theta}
$$

所以

$$
\alpha = \operatorname{arctg} \left(\operatorname{tg} \theta - \frac {\operatorname{gt} _ {0}}{v _ {0} \cos \theta}\right)
$$

(3) 

$$
\because \quad a _ {x} = v _ {x} ^ {\prime} = (v _ {0} \cos \theta) _ {t} ^ {\prime} = 0
$$

$$
\therefore \quad a _ {x} \mid_ {t = t _ {0}} = 0
$$

又

$$
\begin{array}{r l} & a _ {y} = v _ {y} ^ {\prime} = (v _ {0} \sin \theta - g t) _ {t} ^ {\prime} = - g \\ & \therefore \quad a _ {y} | _ {t = t _ {0}} = - g \end{array}
$$

对于由参数方程所确定的函数的二阶导数，可按复合函数求导法及商的求导法则而直接求出。即

如果 $\left\{ \begin{array}{l} x = f(t), \\ y = \varphi(t). \end{array} \right.$ 其中 $f'(t), \varphi'(t), f''(t), \varphi''(t)$ 都存在，而且 $f'(t) \neq 0$ 。因为 $y_x'$ 是一个以 $x$ 为自变量的复合函

数，即由

$$
y _ {x} ^ {\prime} = \frac {\varphi^ {\prime} (t)}{f ^ {\prime} (t)}, t = f ^ {- 1} (x)
$$

复合而成，根据复合函数求导法则，可得

$$
y ^ {\prime \prime} = \frac {d y ^ {\prime}}{d x} = \frac {d y ^ {\prime}}{d t} \cdot \frac {d t}{d x}
$$

因为

$$
\begin{array}{r l} \frac {d y ^ {\prime}}{d t} & = \left[ \frac {\varphi^ {\prime} (t)}{f ^ {\prime} (t)} \right] ^ {\prime} = \frac {f ^ {\prime} (t) \varphi^ {\prime \prime} (t) - \varphi^ {\prime} (t) \cdot f ^ {\prime \prime} (t)}{\left[ f ^ {\prime} (t) \right] ^ {2}} \\ \frac {d t}{d x} & = \frac {1}{\frac {d x}{d t}} = \frac {1}{f ^ {\prime} (t)}. \end{array}
$$

所以

$$
y ^ {\prime \prime} = \frac {f ^ {\prime} (t) \varphi^ {\prime \prime} (t) - \varphi^ {\prime} (t) f ^ {\prime \prime} (t)}{\left[ f ^ {\prime} (t) \right] ^ {3}}
$$

这就是求参数方程所确定的函数的二阶导数的公式。它是比较复杂的。读者应掌握它的推导过程，不必去记忆。因为在实际计算时，我们都是根据上述方法进行推导，并不是死套公式。

我们只要注意 $y''$ 也还是一个以 $x$ 为自变量的复合函数，则可以用同样的方法求出其三阶导数。四阶以上的导数可依次类推而得。

例 5 求下列参数方程所确定的函数的二阶导数 $y_{x}^{\prime\prime}$ .

$$
\left\{ \begin{array}{l} x = t ^ {2}, \\ y = t ^ {3}; \end{array} \right. \quad (1) \quad \left\{ \begin{array}{l} x = a (t - \sin t), \\ y = a (1 - \cos t). \end{array} \right. \tag {2}
$$

解 (1) $y' = \frac{y_t'}{w_t'} = \frac{3t^2}{2t} = \frac{3t}{2}$ 

$$
\begin{array}{r l} y ^ {\prime \prime} & = \frac {d y ^ {\prime}}{d x} = \frac {d y ^ {\prime}}{d t} \cdot \frac {d t}{d x} \\ & = \left(\frac {3 t}{2}\right) ^ {\prime} \cdot \frac {1}{2 t}. \\ & = \frac {3}{4 t} \end{array}
$$

$$
\begin{array}{r l} y ^ {\prime} & = \frac {y _ {t} ^ {\prime}}{x _ {t} ^ {\prime}} = \frac {a \sin t}{a (1 - \cos t)} = \frac {\sin t}{1 - \cos t} \\ & = \frac {2 \sin \frac {t}{2} \cdot \cos \frac {t}{2}}{2 \sin^ {2} \frac {t}{2}} = \frac {\cos \frac {t}{2}}{\sin \frac {t}{2}} \\ & = c t g \frac {t}{2} \end{array}
$$

$$
\begin{array}{r l} y ^ {\prime \prime} & = \frac {d y ^ {\prime}}{d x} = \frac {d y ^ {\prime}}{d t} \cdot \frac {d t}{d x} \\ & = \left(\operatorname{ctg} \frac {t}{2}\right) ^ {\prime} \cdot \frac {1}{a (1 - \cos t)} \\ & = \frac {- \frac {1}{2} \csc^ {2} \frac {t}{2}}{2 a \sin^ {2} \frac {t}{2}} \\ & = - \frac {1}{4 a \sin^ {4} \frac {t}{2}} \end{array}
$$

例6 求证： $\left\{ \begin{array}{l}x = e^t\sin t\\ y = e^t\cos t \end{array} \right.$ 所确定的函数 $y(x)$ 满足关系式

$$
y ^ {\prime \prime} (x + y) ^ {2} = 2 (x y ^ {\prime} - y).
$$

证 $dx = e^{t}(\sin t + \cos t)dt$ 

$$
d y = e ^ {t} (\cos t - \sin t) d t
$$

所以

$$
\begin{array}{r l} y ^ {\prime} & = \frac {d y}{d x} = - \frac {e ^ {t} (\cos t - \sin t) d t}{e ^ {t} (\sin t + \cos t) d t} \\ & = \frac {\cos t - \sin t}{\sin t + \cos t} \end{array}
$$

$$
\begin{array}{r l} y ^ {\prime \prime} & = \frac {d y ^ {\prime}}{d x} = \frac {d \left(\frac {\cos t - \sin t}{\sin t + \cos t}\right)}{d x} \\ & = \frac {(- \sin t - \cos t) (\sin t + \cos t) - (- (\cos t - \sin t) (\cos t - \sin t)}{(\sin t + \cos t) ^ {2}} d t \\ & = \frac {e ^ {t} (\sin t + \cos t) d t}{e ^ {t} (\sin t + \cos t) ^ {3}} \\ & = - \frac {2}{e ^ {t} (\sin t + \cos t) ^ {3}} \end{array}
$$

$$
\begin{array}{r l} \text {   y   } & y ^ {\prime \prime} (x + y) ^ {2} = - \frac {2}{e ^ {t} (\sin t + \cos t) ^ {3}} \cdot (e ^ {t} \sin t + e ^ {t} \cos t) ^ {2} \\ & = - \frac {2 e ^ {t}}{\sin t + \cos t} \end{array}
$$

又

$$
\begin{array}{r l} {2 (x y ^ {\prime} - y)} & {= 2 \bigg (e ^ {t} \sin t \cdot \frac {\cos t - \sin t}{\sin t + \cos t} - e ^ {t} \cos t \bigg)} \\ & {= 2 e ^ {t} \bigg (\frac {\sin t \cos t - \sin^ {2} t - \sin t \cos t - \cos^ {2} t}{\sin t + \cos t} \bigg)} \\ & {= - \frac {2 e ^ {t}}{\sin t + \cos t}} \end{array}
$$

所以

$$
\boldsymbol {y} ^ {\prime \prime} (x + y) ^ {2} = 2 (x y ^ {\prime} - y)
$$

在平面解析几何中，曲线也经常由极坐标方程

$$
\rho = \rho (\theta)
$$

给出，利用极坐标与直角坐标的关系

$$
\left\{ \begin{array}{l} x = \rho \cos \theta \\ y = \rho \sin \theta \end{array} \right.
$$

并把 $\rho = \rho(\theta)$ 代入，则可得到所给曲线的以 $\theta$ 为参数的参数方程

$$
\left\{ \begin{array}{l} x = \rho (\theta) \cos \theta \\ y = \rho (\theta) \sin \theta \end{array} \right.
$$

这样就可以应用参数方程微分法，求出用 $\theta$ 来表示曲线的导数。

$$
\begin{array}{r l} y ^ {\prime} & = \frac {d y}{d x} \frac {\frac {d y}{d \theta}}{\frac {d x}{d \theta}} = \frac {\rho^ {\prime} (\theta) \sin \theta + \rho (\theta) \cos \theta}{\rho^ {\prime} (\theta) \cos \theta - \rho (\theta) \sin \theta} \\ & = \frac {\rho^ {\prime} (\theta) \operatorname{tg} \theta + \rho (\theta)}{\rho^ {\prime} (\theta) - \rho (\theta) \operatorname{tg} \theta} \end{array}
$$

极点为原点，极轴为 x 轴，则通过曲线上一点 $M(\rho, \theta)$ 

的切线与极轴所夹的角 $\alpha$ 的正切 $\operatorname{tg} \alpha$ 就是该点相应的 $\frac{dy}{dx}$ 。应注意 $\rho'(\theta)$ 并没有这种几何意义。

通常在极坐标系下讨论曲线性质时，曲线上点的极径与过该点的切线之夹角 $\varphi$ 常起作用，下面我们建立 $\varphi$ 与$\rho'(\theta)$ 之间的关系

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/f7cc4b43-4faa-4095-80e9-80d7d860941b/7772d7520136467121f60c7fed7145b2c8a57be8a43b2ba9802b4b58eb931f46.jpg)



图7-5


从图7-5可以看出 $\varphi = \alpha -\theta$ 

所以

$$
\operatorname{tg} \varphi = \operatorname{tg} (\alpha - \theta) = \frac {\operatorname{tg} \alpha - \operatorname{tg} \theta}{1 + \operatorname{tg} \alpha \operatorname{tg} \theta}
$$

将 $\operatorname{tg} a = y'$ 的表达式代入，

$$
\operatorname{tg} \varphi = \frac {\frac {\rho^ {\prime} (\theta) \operatorname{tg} e + \rho (\theta)}{\rho^ {\prime} (\theta) - \rho (\theta) \operatorname{tg} \theta} - \operatorname{tg} \theta}{1 + \frac {\rho^ {\prime} (\theta) \operatorname{tg} \theta + \rho (\theta)}{\rho^ {\prime} (\theta) - \rho (\theta) \operatorname{tg} \theta} \cdot \operatorname{tg} \theta}
$$

化简整理可得

$$
\operatorname{tg} \varphi = \frac {\rho (\theta)}{\rho^ {\prime} (\theta)}
$$

或

$$
\rho^ {\prime} (\theta) = \frac {\rho (\theta)}{\operatorname{tg} \varphi} = \rho (\theta) \operatorname{ctg} \varphi
$$

利用以上公式可以求出曲线的极径与切线之间的夹角 $\varphi$ 。

例7 试用 $\theta$ 表示心脏线 $\rho = a(1 - \cos \theta)$ 的 $\frac{dy}{dx}$ 

解

$$
\begin{array}{r l} & {x = \rho \cos \theta = \alpha (1 - \cos \theta) \cos \theta} \\ & {\qquad = \alpha (\cos \theta - \cos^ {2} \theta)} \\ & {y = \rho \sin \theta = \alpha (1 - \cos \theta) \sin \theta} \\ & {\qquad = \alpha (\sin \theta - \sin \theta \cos \theta)} \end{array}
$$

$$
\therefore y ^ {\prime} = \frac {d y}{d x} = \frac {\frac {d y}{d \theta}}{\frac {d x}{d \theta}} = \frac {\alpha [ \cos \theta - (\cos^ {2} \theta) - \sin^ {2} \theta) ]}{\alpha (- \sin \theta + 2 \cos \theta \sin \theta)}
$$

$$
\begin{array}{l} = - \frac {\cos \theta - \cos 2 \theta}{\sin \theta - \sin 2 \theta} \\ = \frac {\sin \frac {3 \theta}{2} \sin \frac {\theta}{2}}{\cos \frac {3 \theta}{2} \sin \frac {\theta}{2}} \\ = \operatorname{tg} \frac {3 \theta}{2} \end{array}
$$

也可以直接利用公式进行计算

$$
\because \quad \rho^ {\prime} (\theta) = a (1 - \cos \theta) ^ {\prime} = a \sin \theta
$$

r 

$$
\begin{array}{r l} \frac {d y}{d x} & = \frac {\rho^ {\prime} (\theta) \operatorname{tg} \theta + \rho (\theta)}{\rho^ {\prime} (\theta) - \rho (\theta) \operatorname{tg} \theta} \\ & = \frac {a \sin \theta \operatorname{tg} \theta + a (1 - \cos \theta)}{a \sin \theta - a (1 - \cos \theta) \operatorname{tg} \theta} \\ & = \frac {\cos \theta - \cos 2 \theta}{\sin 2 \theta - \sin \theta}. \\ & = \operatorname{tg} \frac {3 \theta}{2} \end{array}
$$

例8 求曲线 $l_{1}: \rho = \alpha \sin \theta$ 与 $l_{2}: \rho = \alpha \cos 2\theta$ 之交角。（两曲线在交点处的切线的夹角）

解 由方程组

$$
\left\{ \begin{array}{l} \rho = a \sin 2 \theta \\ \rho = \alpha \cos 2 \theta \end{array} \right.
$$

得

$$
\mathrm{tg} 2 \theta = 1, 2 \theta = \frac {\pi}{4}
$$

$$
\therefore \quad \theta = \frac {\pi}{8}
$$

对于 $\ell_{1}:\quad\operatorname{tg}\varphi_{1}=\frac{\rho(\theta)}{\rho'(\theta)}=\frac{a\sin2\theta}{2a\cos2\theta}=\frac{1}{2}\operatorname{tg}2\theta$ 

$$
\therefore \quad \operatorname{tg} \varphi_ {1} \Big | _ {\theta = \frac {\pi}{8}} = \frac {1}{2}
$$

对于 $l_{2}$ : $\operatorname{tg} \varphi_{2} = \frac{\rho(\theta)}{\rho'(\theta)} = \frac{a \cos 2\theta}{-2a \sin 2\theta} = -\frac{1}{2} \operatorname{ctg} 2\theta$ 

$$
\therefore \quad \left. \operatorname{tg} \varphi_ {2} \right| _ {\theta = \frac {\pi}{3}} = - \frac {1}{2}
$$

设 $l_{1}$ 和 $l_{2}$ 的切线的夹角为 $\psi$ ，则因为

$$
\operatorname{tg} \psi = | \operatorname{tg} (\alpha_ {1} - \alpha_ {2}) |
$$

而

$$
\alpha_ {1} = \varphi_ {1} + \theta , \alpha_ {2} = \varphi_ {2} + \theta
$$

$$
\alpha_ {1} - \alpha_ {2} = \varphi_ {1} - \varphi_ {2}
$$

因此

$$
\begin{array}{r l} \operatorname{tg} \psi = | \operatorname{tg} (\varphi_ {1} - \varphi_ {2}) | & = \left| \frac {\operatorname{tg} \varphi_ {1} - \operatorname{tg} \varphi_ {2}}{1 + \operatorname{tg} \varphi_ {1} \operatorname{tg} \varphi_ {2}} \right| \\ & = \left| \frac {\frac {1}{2} + \frac {1}{2}}{1 - \frac {1}{4}} \right| = \frac {4}{3} \end{array}
$$

所以

$$
\psi = \operatorname{arctg} \frac {4}{3}
$$

## 练习七

1. 求下列参数方程所确定的函数在点 $t = t_0$ 的导数值

$$
\left\{ \begin{array}{l} x = 1 - t ^ {2} \\ y = t - t ^ {3} \end{array} \quad t _ {0} = \frac {\sqrt {2}}{2}; \right.
$$

$$
\left\{ \begin{array}{l} x = t - \sin t \\ y = 1 - \cos t \end{array} \quad t _ {0} = \frac {\pi}{2} \right.
$$

(3) $\left\{ \begin{array}{l} x = \cos^4 t \\ y = \sin^4 t \end{array} \right.\quad t_0 = 0;$ (4) $\left\{ \begin{array}{l} x = \ar \csc \frac{t}{\sqrt{1 + t^2}} \\ y = \arccos \frac{1}{\sqrt{1 + t^2}} \end{array} \right.\quad t_0 = -1.$ 

2. 求由下列参数方程所确定函数的导数 $y_x'$ 及二阶导数 $y_x'$ 。

(1) $\begin{cases} x = 2t - t^2, \\ y = 3t - t^3; \end{cases}$ (2) $\begin{cases} x = \sqrt{1 + t}, \\ y = \sqrt{1 - t}; \end{cases}$ (3) $\begin{cases} x = 1 + e^{a\varphi}, \\ y = a\varphi + e^{-a\varphi}; \end{cases}$ (4) $\begin{cases} x = \ln (1 + t^2), \\ y = t - \operatorname{arctg} t; \end{cases}$ (5) $\begin{cases} x = a(\cos t + t\sin t), \\ y = a(\sin t - t\cos t); \end{cases}$ (6) $\begin{cases} x = f'(t), \\ y = tf'(t) - f(t); \end{cases}$ 

3. 求证 $x = \frac{1 + \ln t}{t^2}, y = \frac{3 + 2\ln t}{t}$ 所确定的函数满足方程 $yy' - 2x(y')^2 = 1$ 

4. 求下列曲线在指定点处的切线方程
(1) $\left\{\begin{aligned}x &= \frac{2t + t^{2}}{1 + t^{3}}, \\ y &= \frac{2t - t^{2}}{1 + t^{3}};\end{aligned}\right.$ 在 t = 1 处；
(2) $\left\{\begin{aligned}x &= a(t - \sin t), \\ y &= a(1 - \cos t);\end{aligned}\right.$ 在 $t = t_{0}$ 处。

5. 求证在曲线 $x = a\cos^3\theta, y = a\sin^3\theta (0 \leqslant \theta \leqslant 2\pi)$ 上，而不在坐标轴上的点处的切线，被 $x$ 轴与 $y$ 轴所截的部分，其长度一定。

## 6. 已知质点运动方程

$$
\left\{ \begin{array}{l} x = 1 + 2 t - t ^ {2} \\ y = 4 t ^ {2} \end{array} \right.
$$

(1) 为求质点出发时所在的位置；

(2) t=2 秒时的水平与竖直方向的速度：

(3) 求水平方向加速度与竖直方向加速度。

7. 物体沿半径为 $R$ 的圆周以等角速度 $\pmb{w}$ 运度，其参数方程为

$$
\left\{ \begin{array}{l} x = R \cos \omega t, \\ y = R \sin \omega t. \end{array} \right.
$$

试求(1) 物体在时刻 t 的运动方向；

(2) 物体在时刻 t 的运动速度.

8. 用 $\theta$ 表示下列曲线的 $\frac{dy}{dx}$ :

(1) $\rho = \alpha\theta$ ; (阿基米德螺线)

(2) $\rho = a(1 + \cos \theta)$ ; (心脏线)

(3) $\rho = a e^{m\theta}$ . (对数螺线)

9. 求直线 $\rho \sin \theta = 2a$ 与抛物线 $\rho = a\sec^2\frac{\theta}{2}$ 之交角。

10. 证明直线 $\rho \cos \theta = 2a$ 与圆 $\rho = 5a\sin \theta$ 交角为 $\operatorname{arctg}\frac{3}{4}$ .

## 练习题答案

## 练习一

1. $f(x^{2} + 1) = \frac{1}{x^{4} + 2x^{2} + 2},$ $f(t^2) = -\frac{1}{1 + t^4},$ 

$$
f (\sin y) = \frac {1}{1 + \sin^ {2} y}.
$$

2. $f[\varphi (x)] = 2^{2x},$ $\varphi [f(x)] = 2^{x^2}$ ， $f[f(x)] = x^4.$ 

## 练习二

2. (1) $y' = 2(x + 2)(x + 3)^{2}(3x^{2} + 11x + 9)$ ; 

(2) $y' = \frac{(1 - x)^{p-1}}{(1 + x)^{q+1}} [-p - q + (q - p)x]$ ; 

(3) $y' = \frac{1 + 2x^2}{\sqrt{1 + x^2}};$ 

(4) $y' = \left(\frac{1 + x^2}{1 - x^2}\right)^{-\frac{1}{2}} \frac{2x}{(1 - x^2)^2}$ ; 

(5) $y' = \frac{1 + 2\sqrt{x}}{4\sqrt{x + \sqrt{x}}\sqrt{x}}$ ; 

(6) $y' = n \sin^{n-1} x \cdot \cos[(n+1)x]$ 

(7) $y' = \frac{2}{(1 - x)^2} \sec^2\left(\frac{1 + x}{1 - x}\right);$ 

(8) $y' = \frac{2\sin x(\cos x\sin x^2 - x\sin x\cos x^2)}{\sin^2x^2}$ , 

(9) $y_{1} = \frac{2}{\sin^{2}x};$ 

(10) $y' = -\frac{16\cos^2\frac{x}{a}}{a\sin^3\frac{2x}{a}};$ 

(11) $y' = -6\cos[\cos^2(\operatorname{tg}^3 x)]\cos(\operatorname{tg}^3 x)\sin(\operatorname{tg}^3 x)$ $\cdot \operatorname{tg}^2 x \sec^2 x;$ 

(12) $y' = e^x (1 + x)\cos (xe^x);$ 

(13) $y' = -\frac{1}{x^2} \sec^2 \frac{1}{x} \cdot 2^{\tan \frac{1}{x}} \cdot \ln 2;$ 

(14) $y' = 2^{\frac{x}{\ln x}} \cdot \ln 2 \frac{(\ln x - 1)}{(\ln x)^2}$ ; 

(15) $y^{1} = -\frac{1}{2} e^{(1 - \sin x)\frac{1}{2}} \frac{\cos x}{\sqrt{1 - \sin x}};$ 

(16) $y' = \sin \frac{2(1 - \ln x)}{x} \cdot \frac{\ln x - 2}{x};$ 

(17) $y' = \frac{6}{x \ln x \ln (\ln^3 x)}$ ; 

(18) $y' = \frac{2x}{(1 + x^2)\cos^2[\ln(1 + x^2)]}$ ; 

(19) $y' = \frac{1}{\cos x}$ ; 

(20) $y' = \frac{\log_a e}{\sqrt{x} (x - 1)};$ 

(21) $y' = \frac{1}{3x^2 - 2}$ ; 

(22) $y' = -\frac{2}{\sqrt{x^2 + 1}}$ . 

3. (1) $y' = 2xf_{x^2}(x^2)$ ; 

(2) $y' = e^{f(x)}[e^x f'_e x (e^x) + f(e^x)f'_x(x)]$ ; 

(3) 设 $f[f(x)] = u, \quad f(x) = v,$ $y' = f_{\nu}'(v) \cdot f_{\nu}'(u) \cdot f_{x}'(x);$ 

(4) $y' = \sin 2x[f'( \sin^2 x) - f'( \cos^2 x)]$ . 

4. (1) $y'' = -\frac{a^2}{\sqrt{(a^2 - x^2)^3}}$ ; 

(2) $y'' = 3^x (\ln 3)^2;$ 

(3) $y'' = e^{2x}f''(e^x) + e^x f'(e^x);$ 

(4) $y'' = \frac{f(x)f''(x) - f^{12}(x)}{f^2(x)}$ , 

6. (1) $y^{(n)} = (-3)^{n} e^{-3x}$ ; 

(2) $y^{(n)} = 2^{n-1}\cos\left(2x + \frac{n\pi}{2}\right);$ 

(3) $y^{(n)} = \frac{(-1)^{n-1}(n-1)a^n}{(ax + b)^n}$ ; 

(4) $y^{(n)} = a_{n} \cdot n!$ . 

## 练习三

1. (1) $y' = -\frac{1}{\sqrt{x^4 - x^2}}$ ;  
(2) $y' = -\frac{1}{2\sqrt{x}(1 + x)}$ ;  
(3) $y' = \frac{x}{|x|\sqrt{1 - x^2}}$ ; 

(4) $y' = -\frac{1}{2\sqrt{1 - x^2}}$ ; 

(5) $y' = \frac{\cos x}{2\sqrt{\sin x(1 - \sin x)}}$ ; 

(6) $y' = \frac{\sin 2x}{|\sin x| \sqrt{1 + \cos^2 x}}$ ; 

(7) $y' = \frac{\cos 2x}{\sqrt{1 - \sin^2 x \cos^2 x}};$ 

(8) $y' = \frac{1}{x \ln 2(1 + \log_2^2 5x)}$ ; 

(9) $y' = \frac{1}{x(1 + \ln^2 x)} + \frac{1}{(1 + x^2)\operatorname{arctg} x}$ ; 

(10) $y' = \sqrt{a^2 - x^2}$ ; 

(11) $y' = 2e^{x}\sqrt{1 - e^{2x}}$ ; 

(12) $y' = \frac{1}{a + b\cos x}$ ; 

(13) $y' = -\frac{2}{\sqrt{1 - x^2}} \arccos x \ln^2 (\arccos x)$ , 

(14) $y' = \frac{-2xe^{-x^2}\arcsin(e^{-x^2})}{(1 - e^{-2x^2})^{\frac{3}{2}}}$ 

2. (1) $\frac{2}{1 + x^2}$ ; (2) $\frac{1}{1 + x^2}$ ; 

(3) $\frac{1}{2(1 + x^2)}$ ; (4) $\frac{1}{(1 + x^2)(1 + \operatorname{arctg}^2 x)}$ . 

4. $\frac{-2x}{\sqrt{1 - x^4} (1 - \sqrt{1 - x^4})}$ . 

## 练习四

1. $y' = \frac{2x^2 - 3x - 1}{\sqrt[3]{(x + 1)(x - 2)^2}}$ ; 

2. $y' = \frac{1 - x - x^2}{1 - x^2} \sqrt{\frac{1 - x}{1 + x}}$ . 

3. $y' = (x + \sqrt{1 + x^2})^n \frac{n}{\sqrt{1 + x^2}}$ . 

4. $y' = \frac{1}{2} \left( \frac{1}{x-1} + \frac{1}{x-2} - \frac{1}{x-3} \sqrt{\frac{(x-1)(x-2)}{x-3}} \right)$ . 

5. $y' = \sqrt{1 + x^2} \sqrt{1 - x^2} \left( \frac{x \sqrt{1 - x^2}}{1 + x^2} - \frac{x \ln \sqrt{1 + x^2}}{2 \sqrt{1 - x^2}} \right)$ . 

6. $y' = \frac{(\ln x)^{\ln x}}{x} [1 + \ln (\ln x)]$ . 

$$
y ^ {\prime} = (\operatorname{tg} 2 x) ^ {\operatorname{ctg} \frac {x}{2}} \left(\frac {4 \operatorname{ctg} \frac {x}{2}}{\sin 4 x} - \frac {\ln \operatorname{tg} 2 x}{2 \sin^ {2} \frac {x}{2}}\right)
$$

$$
y ^ {\prime} = 2 ^ {x} x ^ {2 2} \left(\ln 2 \ln x + \frac {1}{x}\right) + x ^ {x ^ {2} + 1} (2 \ln x + 1). \tag {8.}
$$

$$
\begin{array}{r l} 9. & y ^ {\prime} = (\operatorname{tg} x) ^ {x} \ln \operatorname{tg} x + x (\operatorname{tg} x) ^ {x - 1} \sec^ {2} x + x ^ {\operatorname{tg} x} (\ln x) \sec^ {2} x \\ & \quad + \operatorname{tg} x \cdot x ^ {\operatorname{tg} x - 1}. \end{array}
$$

10. $y' = 1 + x^x (\ln x + 1) + x^{x^x} [x^x \ln x (\ln x + 1) + x^{x^{-1}}]$ . 

## 练习五

1. (1) $dy = 1 + x)^{p - 1}(1 - x)^{q - 1}[p - q - (p + q)x]dx;$ 

(2) $dy = \frac{a^2}{(a^2 - x^2)^{\frac{3}{2}}} dx;$ 

(3) $dy = n(\sin x + \cos x)^{n - 1}(\cos x - \sin x)dx,$ 

(4) $dy = -\sin 2x\cos (\cos 2x)dx;$ 

(5) $dy = -\ln 2\sin x \cdot 2^{\cos x} dx;$ 

(6) $dy = (ae^{ax}\cos bx - be^{av}\sin bx)dx;$ 

(7) $dy = \frac{6}{x}\lg e\lg^2 x^2 dx;$ 

(8) $dy = \operatorname{ctg} x \sec^2 x dx$ ; 

(9) $dy = \frac{dx}{|x|\sqrt{x^2 - 1}}$ 

(10) $dy = \frac{-dx}{(1 + x)\sqrt{2x(1 - x)}}.$ 

2. (1) $\frac{u du + v dv}{\sqrt{u^2 + v^2}}$ ; (2) $e^{z + \nu}(du + dv)$ ; 

(3) $[\operatorname{ctg}(u + v)](du + dv)$ ; (4) $\frac{vdu - udv}{u^2 + v^2}$ . 

## 练习六

1. (1) $y' = -\frac{2x + 3y}{3x + 8y}$ ; (2) $y' = \frac{1 - y^3}{1 + 3xy^2 + 4y^3}$ ; 

(3) $y' = \frac{y(1 - x)}{x(y - 1)}$ ; (4) $y' = \frac{y\ln y - y^2}{xy - x}$ ; 

(5) $y' = 1 + \frac{1}{y^2}$ ; 

(6) $y' = -\frac{1 + 2x \sin(x^2 + y)}{\sin(x^2 + y)}$ , 

(7) $y' = \frac{\cos y - \cos(x + y)}{x \sin y + \cos(x + y)}$ ; 

(8) $y' = -\frac{2x \sin 2x + xy e^{xy} + y}{x^2 e^{xy} + x \ln x}$ . 

2. (1) $y' \bigg|_{\substack{x=0 \\ y=1}} = -\frac{1}{2};$ (2) $y' \bigg|_{\substack{x-\frac{\pi}{2} \\ y=0}} = -2;$ (3) $y' \bigg|_{\substack{x=1 \\ y=-e}} = e(e-1);$ (4) $y' \bigg|_{\substack{x=0 \\ y=\pm 1}} = \frac{1}{2}.$ 

3. (1) $y'' = \frac{2(b^2 - 4ac)}{(bx + 2cy)^3}$ ; 

(2) $y'' = \frac{(3 - y)e^{2y}}{(2 - y)^3}$ , 

(3) $y'' = \frac{2x - e^y(y^2 - 2y)}{(e^y + x)^3}$ ; 

(4) $y'' = \frac{2(x^2 + y^2)}{(x - y)^3}$ . 

4. $y^{\prime}|_{x - 1} = 1;$ $y^{\prime \prime}|_{x - 1} = 0.$ 6. (1) $2x - 5y + 3 = 0;$ (2) $x + y - 8 = 0;$ (3) $x - ey + e = 0$ (4) $y = \frac{\pi^2}{3}$ . 

7. 切线 $x + 2y - 3 = 0$ ，法线 $2x - y - 1 = 0$ .

8. $x + y = 0, x + 25y = 0.$ 

10. $\theta = \frac{\pi}{2}$ . 

## 练习七

1. (1) $\frac{\sqrt{2}}{4}$ (2) 1; (3) 0; (4) -1. 

2. (1) $y' = \frac{3}{2}(1 + t)$ ; $y'' = \frac{3}{4(1 - t)}$ ; 

(2) $y' = -\frac{x}{y}$ , 

$$
y ^ {\prime \prime} = - \frac {2}{y ^ {3}},
$$

(3) $y' = e^{-a\varphi}(1 - e^{-a\varphi}), \quad y'' = e^{-2a\varphi}(2e^{-a\varphi} - 1)$ 

(4) $y' = \frac{t}{2}$ , 

$$
y ^ {\prime \prime} = - \frac {1 + t ^ {2}}{4 t},
$$

(5) $y' = \operatorname{tg} t,$ 

$$
y ^ {\prime \prime} = \frac {\sec^ {3} t}{a t};
$$

(6) $y' = t$ , 

$$
y ^ {\prime \prime} = \frac {1}{f ^ {\prime \prime} (t)}.
$$

4. (1) $3x - y - 4 = 0$ ; 

(2) $y - 2a = \operatorname{ctg}\frac{t_0}{2}(x - at_0)$ . 

6. (1) $(1, 0)$ ; 

(2) $v_{x} = -2, \quad v_{y} = 16;$ 

(3) $a_{x} = -2, \quad a_{y} = 8.$ 

7. (1) $\frac{dy}{dx} = -\operatorname{ctg}\omega t;$ 

(2) $\alpha = R\omega_{\bullet}$ 

8. (1) $\frac{dy}{dx} = \operatorname{tg}(\theta + \operatorname{arctg}\theta)$ ; 

(2) $\frac{dy}{dx} = -\operatorname{ctg}\frac{3\theta}{2}; (\theta \neq 0, \theta \neq \frac{2\pi}{3})$ 

(3) $\frac{dy}{dx} = \operatorname{tg}\left(\theta + \operatorname{arctg} \frac{1}{m}\right)$ . 

9. $\theta = \frac{\pi}{4}$ . 

```json
Document generated by Anna's Archive around 2023-2024 as part of the DuXiu collection (https://annas-blog.org/duxiu-exclusive.html).

Images have been losslessly embedded. Information about the original file can be found in PDF attachments. Some stats (more in the PDF attachments):
{
    "filename": "XzEwOTQ0MDA4LnppcA==",
    "filename_decoded": "_10944008.zip",
    "filesize": 2994210,
    "md5": "496f4b9905892c3705e813aef2cc349f",
    "header_md5": "00fa85cb1bf1d551f2bb9519fcb4a95d",
    "sha1": "3083867110826f370136bb8b82df3c78bf726b68",
    "sha256": "41d38ff74960a858cd843c88eb9a417b8050aa02884786a4a4d45e41c44d672c",
    "crc32": 2371807897,
    "zip_password": "",
    "uncompressed_size": 3134521,
    "pdg_dir_name": "",
    "pdg_main_pages_found": 92,
    "pdg_main_pages_max": 92,
    "total_pages": 98,
    "total_pixels": 323706496,
    "pdf_generation_missing_pages": false
} 
```