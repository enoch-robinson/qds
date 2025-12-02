HostName 10.176.34.29
Port 3322
User root
/workspace/QDS/proc

参考code/README.md

不安装pytorch,torchdiffqe

重新编译关于cython文件，python3 setup.py build_ext --inplace

install python3-dev

在main.py加变量order初始化可为2,4,6等
main.py里nvar = utility.namevar函数调用参数不够,'species' and 'order'
main.py循环里params字典里加order和dim

init.py第133行np.int已不可用，用python里int代替

不同的流方程（例如spinless_fermion.py中）代码中可能有错误(还未全部补全)
# flow_static_int中：
    无
# flow_dyn_int_imb方法中：
    init[:n**2] = (H2).reshape(n**2)改写
    init = init.at[:n**2].set((H2).reshape(n**2))

    init[n**2:] = (H4).reshape(n**4)改写
    init = init.at[n**2:].set((H4).reshape(n**4))

    sol_int[0] = init改写
    sol_int = sol_int.at[0].set(init)