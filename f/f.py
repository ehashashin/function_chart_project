import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from matplotlib.ticker import MultipleLocator
from sympy import symbols, sympify, lambdify, latex
from matplotlib.ticker import MaxNLocator

st.set_page_config(page_title="رسم نمودار تابع", layout="wide")
st.title("نمودار تابع📊 :")
st.sidebar.header("تنظیمات نمودار")
user_input = st.sidebar.text_input("و سینتکس پایتون x ضابطه تابع بر حسب", value="x**2")
x_min = st.sidebar.number_input("نقطه ی شروع دامنه: ", value=-100)
x_max = st.sidebar.number_input("نقطه پایان دامنه: ", value=100)
if x_min > x_max:
    st.sidebar.error("""خطا: نقطه آغاز دامنه نباید بیشتر از نقطه ی آغازش باشد!
                     .برای کشیدن نمودار آن را اصلاح کنید""")
    st.stop()
if (x_max - x_min) > 400:
    st.sidebar.error("""خطا: دامنه نباید بیشتر از 400 واحد باشد!
                    .برای کشیدن نمودار آن را اصلاح کنید""")
    st.stop()
try:
    x_sym = symbols('x')
    expression = sympify(user_input)
    f = lambdify(x_sym, expression, "numpy")
    m = (x_max-x_min)/400
    x = np.arange(x_min,x_max+m,m)
    y = f(x)
    
    if np.isscalar(y): 
        y = np.full_like(x, y)

    figure, axes = plt.subplots(figsize= (6,6))
    plt.tight_layout()
    empty_x = (x.max()-x.min())*0.2
    empty_y = (y.max()-y.min())*0.2
    if empty_x==0:
        empty_x = x.max()*0.2
    if empty_y==0:
        empty_y = y.max()*0.2
    axes.set_xlim(-x.max() - empty_x, x.max() + empty_x)
    axes.set_ylim(-y.max() - empty_y, y.max() + empty_y)
    axes.plot(x,y)
    if x_max%10==0:
        step_x = x_max//5
    else:
        step_x = ((x_max//10+1)*10)//5
    if y.max()%10==0:
        step_y = y.max()//5
    else:
        step_y = ((y.max()//10+1)*10)//5
    axes.xaxis.set_major_locator(MultipleLocator(step_x))
    axes.yaxis.set_major_locator(MultipleLocator(step_y))
    axes.ticklabel_format(style='plain', axis='both')  
    axes.spines["bottom"].set_position("zero")
    axes.spines["left"].set_position("zero")
    axes.spines["right"].set_color("none")
    axes.spines["top"].set_color("none")
    plt.grid(True)
    st.latex(f"f(x) = {latex(expression)}")   
    st.pyplot(figure)

except Exception as e:
    st.error(f"خطا در محاسبات: {e}")