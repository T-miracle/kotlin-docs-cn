[//]: # (title: 关键字与运算符)

## 硬关键字 {id=hard-keywords}

以下词法单元始终被解释为关键字，不能直接用作标识符：

 * `as`
     - 用于[类型转换](typecasts.md#unsafe-cast-operator)。
     - 为导入的声明[指定别名](packages.md#导入)。
 * `as?` 用于[安全类型转换](typecasts.md#unsafe-cast-operator)。
 * `break` [终止循环](returns.md)。
 * `class` 声明一个[类](classes.md)。
 * `continue` [进入最内层循环的下一次迭代](returns.md)。
 * `do` 开始一个 [`do/while` 循环](control-flow.md#while-loops)，先执行循环体，再检查条件。
 * `else` 指定 [`if` 表达式](control-flow.md#if-expression)中条件为假时执行的分支。
 * `false` 表示[布尔类型](booleans.md)的假值。
 * `for` 开始一个 [`for` 循环](control-flow.md#for-loops)。
 * `fun` 声明一个[函数](functions.md)。
 * `if` 开始一个 [`if` 表达式](control-flow.md#if-expression)。
 * `in`
     - 指定 [`for` 循环](control-flow.md#for-loops)遍历的对象。
     - 作为中缀运算符，检查某个值是否属于某个[区间](ranges.md)、集合或其他[定义了 `contains` 方法的对象](operator-overloading.md#in-operator)。
     - 在 [`when` 表达式](control-flow.md#when-expressions-and-statements)中执行相同的检查。
     - 将类型形参标记为[逆变](generics.md#declaration-site-variance)。
 * `!in`
     - 检查某个值是否**不属于**某个[区间](ranges.md)、集合或其他[定义了 `contains` 方法的对象](operator-overloading.md#in-operator)。
     - 在 [`when` 表达式](control-flow.md#when-expressions-and-statements)中执行相同的检查。
 * `interface` 声明一个[接口](interfaces.md)。
 * `is`
     - 检查[某个值是否属于指定类型](typecasts.md#is-and-is-operators)。
     - 在 [`when` 表达式](control-flow.md#when-expressions-and-statements)中执行相同的检查。
 * `!is`
     - 检查[某个值是否不属于指定类型](typecasts.md#is-and-is-operators)。
     - 在 [`when` 表达式](control-flow.md#when-expressions-and-statements)中执行相同的检查。
 * `null` 是一个常量，表示不指向任何对象的空引用。
 * `object` [同时声明一个类及其实例](object-declarations.md)。
 * `package` 指定[当前文件所属的包](packages.md)。
 * `return` [从最内层的具名函数或匿名函数返回](returns.md)。
 * `super`
     - [引用超类对方法或属性的实现](inheritance.md#调用超类实现)。
     - [在次构造函数中调用超类构造函数](classes.md#inheritance)。
 * `this`
     - 指代[当前接收者](this-expressions.md)。
     - [在次构造函数中调用同一个类的其他构造函数](classes.md#constructors-and-initializer-blocks)。
 * `throw` [抛出异常](exceptions.md)。
 * `true` 表示[布尔类型](booleans.md)的真值。
 * `try` [开始一个异常处理块](exceptions.md)。
 * `typealias` 声明一个[类型别名](type-aliases.md)。
 * `typeof` 是为将来使用而保留的关键字。
 * `val` 声明只读[属性](properties.md)或[局部变量](basic-syntax.md#variables)。
 * `var` 声明可变[属性](properties.md)或[局部变量](basic-syntax.md#variables)。
 * `when` 开始一个 [`when` 表达式](control-flow.md#when-expressions-and-statements)，从给定分支中选择一个执行。
 * `while` 开始一个 [`while` 循环](control-flow.md#while-loops)，先检查条件，再执行循环体。

## 软关键字 {id=soft-keywords}

以下词法单元仅在特定上下文中作为关键字使用，在其他上下文中可以用作标识符：

 * `by`
     - [将接口的实现委托给另一个对象](delegation.md)。
     - [将属性访问器的实现委托给另一个对象](delegated-properties.md)。
 * `catch` 开始一个[处理特定类型异常](exceptions.md)的代码块。
 * `constructor` 声明[主构造函数或次构造函数](classes.md#constructors-and-initializer-blocks)。
 * `context` 为函数和属性声明[上下文参数](context-parameters.md)。
 * `delegate` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `dynamic` 在 Kotlin/JS 代码中指代[动态类型](dynamic-type.md)。
 * `field`
     - 声明[显式幕后字段](properties.md#explicit-backing-fields)。
     - 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `file` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `finally` 开始一个[退出 `try` 块时总会执行](exceptions.md)的代码块。
 * `get`
     - 声明[属性的 getter](properties.md)。
     - 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `import` [将其他包中的声明导入当前文件](packages.md)。
 * `init` 开始一个[初始化块](classes.md#constructors-and-initializer-blocks)。
 * `param` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `property` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `receiver` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
 * `set`
     - 声明[属性的 setter](properties.md)。
     - 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
* `setparam` 用作[注解使用处目标](annotations.md#annotation-use-site-targets)。
* `value` 与 `class` 一起声明[内联值类](inline-classes.md)。
* `where` 指定[泛型类型形参的约束](generics.md#上界)。

## 修饰符关键字 {id=modifier-keywords}

以下词法单元在声明的修饰符列表中作为关键字使用，在其他上下文中可以用作标识符：

 * `abstract` 将类或成员标记为[抽象](classes.md#abstract-classes)。
 * `actual` 表示[多平台项目](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)中的平台专属实现。
 * `annotation` 声明一个[注解类](annotations.md)。
 * `companion` 声明一个[伴生对象](object-declarations.md#companion-objects)。
 * `const` 将属性标记为[编译期常量](properties.md#编译时常量)。
 * `crossinline` 禁止[传给内联函数的 Lambda 表达式执行非局部返回](inline-functions.md#returns)。
 * `data` 指示编译器[为类生成一组标准成员](data-classes.md)。
 * `enum` 声明一个[枚举类](enum-classes.md)。
 * `expect` 在通用代码中声明[需要由平台模块提供实现](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)的 API。
 * `external` 表示声明由 Kotlin 之外的代码实现，可通过 [JNI](java-interop.md#using-jni-with-kotlin) 或在 [JavaScript](js-interop.md#external-modifier) 中访问。
 * `final` 禁止[重写成员](inheritance.md#overriding-methods)。
 * `infix` 允许通过[中缀表示法](functions.md#infix-notation)调用函数。
 * `inline` 指示编译器[在调用处内联函数及传给它的 Lambda 表达式](inline-functions.md)。
 * `inner` 允许[嵌套类](nested-classes.md)引用外部类的实例。
 * `internal` 将声明标记为[在当前模块内可见](visibility-modifiers.md)。
 * `lateinit` 允许[在构造函数之外初始化非空属性](properties.md#late-initialized-properties-and-variables)。
 * `noinline` 禁用[传给内联函数的 Lambda 表达式的内联优化](inline-functions.md#noinline)。
 * `open` 允许[继承类或重写成员](classes.md#inheritance)。
 * `operator` 表示函数[重载了运算符或实现了某项约定](operator-overloading.md)。
 * `out` 将类型形参标记为[协变](generics.md#declaration-site-variance)。
 * `override` 表示该成员[重写了超类成员](inheritance.md#overriding-methods)。
 * `private` 将声明标记为[在当前类或文件内可见](visibility-modifiers.md)。
 * `protected` 将声明标记为[在当前类及其子类中可见](visibility-modifiers.md)。
 * `public` 将声明标记为[在任意位置均可见](visibility-modifiers.md)。
 * `reified` 将内联函数的类型形参标记为具化类型形参，使其[在运行时可用](inline-functions.md#reified-type-parameters)。
 * `sealed` 声明一个[密封类](sealed-classes.md)，限制哪些类可以直接继承它。
 * `suspend` 将函数或 Lambda 表达式标记为可挂起，以便在[协程](coroutines-overview.md)中使用。
 * `tailrec` 将函数标记为[尾递归函数](functions.md#尾递归函数)，允许编译器用迭代替代递归。
 * `vararg` 允许[为一个形参传入数量可变的实参](functions.md#可变参数数量varargs)。

## 特殊标识符 {id=special-identifiers}

编译器在特定上下文中定义了以下标识符。在其他上下文中，可以将它们用作普通标识符：

 * `field` 在属性访问器中指代[该属性的幕后字段](properties.md#backing-fields)。
 * `it` 在 Lambda 表达式中[隐式引用其唯一参数](lambdas.md#it-implicit-name-of-a-single-parameter)。

## 运算符与特殊符号 {id=operators-and-special-symbols}

Kotlin 支持以下运算符和特殊符号：

 * `+`、`-`、`*`、`/`、`%` 是算术运算符。
     - `*` 还可用于[将数组展开后传给可变参数](functions.md#可变参数数量varargs)。
 * `=`
     - 用作赋值运算符。
     - 用于指定[参数的默认值](functions.md#parameters-with-default-values)。
 * `+=`、`-=`、`*=`、`/=`、`%=` 是[复合赋值运算符](operator-overloading.md#augmented-assignments)。
 * `++`、`--` 是[自增和自减运算符](operator-overloading.md#increments-and-decrements)。
 * `&&`、`||`、`!` 分别表示逻辑与、或、非。按位运算请使用对应的[中缀函数](numbers.md#bitwise-operations)。
 * `==`、`!=` 是[相等性运算符](operator-overloading.md#equality-and-inequality-operators)。对于非基本类型，编译器会将其转换为对 `equals()` 的调用。
 * `===`、`!==` 是[引用相等性运算符](equality.md#referential-equality)。
 * `<`、`>`、`<=`、`>=` 是[比较运算符](operator-overloading.md#comparison-operators)。对于非基本类型，编译器会将其转换为对 `compareTo()` 的调用。
 * `[`、`]` 是[索引访问运算符](operator-overloading.md#indexed-access-operator)，会被转换为对 `get` 或 `set` 的调用。
 * `!!` [断言表达式的值非空](null-safety.md#not-null-assertion-operator)。
 * `?.` 执行[安全调用](null-safety.md#safe-call-operator)，仅当接收者非空时才调用方法或访问属性。
 * `?:` 是 [Elvis 运算符](null-safety.md#elvis-operator)。如果左侧的值为 `null`，则取右侧表达式的值。
 * `::` 创建[成员引用](lambdas.md#function-references)或[类引用](reflection.md#obtain-a-runtime-class)。
 * `.`
     - 访问[成员](classes.md)，包括[嵌套类](nested-classes.md)和[枚举条目](enum-classes.md#working-with-enum-constants)。
     - 定义和调用[扩展](extensions.md)。
     - 限定名称和[包名](packages.md)。
     - 分隔[浮点数字面量](numbers.md#floating-point-types)的整数部分和小数部分。
 * `..`、`..<` 用于创建[区间](ranges.md)。
 * `:` 在声明中分隔名称和类型。
 * `?` 将类型标记为[可空类型](null-safety.md#nullable-types-and-non-nullable-types)。
 * `->`
     - 分隔 [Lambda 表达式](lambdas.md#lambda-expression-syntax)的参数和函数体。
     - 分隔[函数类型](lambdas.md#function-types)中的参数和返回类型声明。
     - 分隔 [`when` 表达式](control-flow.md#when-expressions-and-statements)分支的条件和分支体。
 * `@`
     - 引入[注解](annotations.md#usage)。
     - 声明或引用[循环标签](returns.md)。
     - 声明或引用 [Lambda 标签](returns.md#return-to-labels)。
     - 引用[外层作用域中的 `this`](this-expressions.md#qualified-this)。
     - 引用[外部类的超类](inheritance.md#调用超类实现)。
 * `;` 分隔同一行上的多条语句。
 * `$` 在[字符串模板](strings.md#string-templates)中引用变量或表达式。
 * `_`
     - 代替 [Lambda 表达式](lambdas.md#underscore-for-unused-variables)中未使用的参数。
     - 代替[解构声明](destructuring-declarations.md#unused-variables)中未使用的分量。

有关运算符优先级，请参阅 Kotlin 语法中的[相应说明](https://kotlinlang.org/grammar/#expressions)。
