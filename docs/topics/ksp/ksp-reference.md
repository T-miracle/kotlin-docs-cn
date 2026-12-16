[//]: # (title: Java 注解处理与 KSP 对照表)

<web-summary>Learn how the Java annotation processing API maps to KSP, with KSP 对应项s
在 KSP 中的对应项。</web-summary>

下表列出了 Java 注解处理 API 在 Kotlin 符号处理（KSP）中的对应项。

## 程序元素 {id=program-elements}

| **Java** | **KSP 中最接近的对应项** | **说明** |
| ---------------------- | -------------------------------------------- | ---------------------------------------------- |
| `AnnotationMirror`     | `KSAnnotation`                               |                                                |
| `AnnotationValue`      | `KSValueArgument`                            |                                                |
| `Element`              | `KSDeclaration` / `KSDeclarationContainer`   |                                                |
| `ExecutableElement`    | `KSFunctionDeclaration`                      |                                                |
| `PackageElement` | `KSFile` | KSP 不将包建模为程序元素。 |
| `Parameterizable`      | `KSDeclaration`                              |                                                |
| `QualifiedNameable`    | `KSDeclaration`                              |                                                |
| `TypeElement`          | `KSClassDeclaration`                         |                                                |
| `TypeParameterElement` | `KSTypeParameter`                            |                                                |
| `VariableElement`      | `KSValueParameter` / `KSPropertyDeclaration` |                                                |

## 类型 {id=types}

KSP 使用 `KSTypeReference` 表示未解析的类型，需要显式执行类型解析。
如果需要底层的 `KSType`，例如要检查其声明或可空性，请调用 `KSTypeReference.resolve()`。
详情请参阅[何时解析类型](ksp-kotlin-model.md#when-to-resolve-types)。

| **Java** | **KSP 中最接近的对应项** | **说明** |
| ------------------ | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `ArrayType` | `KSBuiltIns.arrayType` | 仅涵盖 `Array<T>`。原始类型数组映射到专用类，例如 `int[]` 映射到 `IntArray`。 |
| `DeclaredType`     | `KSType` / `KSClassifierReference` |                                                                                                                                |
| `ErrorType`        | `KSType.isError`                   |                                                                                                                                |
| `ExecutableType`   | `KSType` / `KSCallableReference`   |                                                                                                                                |
| `IntersectionType` | `KSType` / `KSTypeParameter`       |                                                                                                                                |
| `NoType` | `KSBuiltIns.unitType` | Kotlin 使用 [`Unit`](functions.md#返回Unit的函数) 代替 `void`。其他种类的 `NoType` 在 KSP 中没有对应项。 |
| `NullType` | | KSP 不适用。 |
| `PrimitiveType` | `KSBuiltIns` | 在 JVM 上，Kotlin 内置类型可以装箱。 |
| `ReferenceType`    | `KSTypeReference`                  |                                                                                                                                |
| `TypeMirror`       | `KSType`                           |                                                                                                                                |
| `TypeVariable`     | `KSTypeParameter`                  |                                                                                                                                |
| `UnionType` | 不适用 | 在 Kotlin 中，每个 catch 块只能指定一个类型。即使是 Java 注解处理器也无法观察到 `UnionType`。 |
| `WildcardType`     | `KSType` / `KSTypeArgument`        |                                                                                                                                |

## 其他 API {id=miscellaneous}

| **Java** | **KSP 中最接近的对应项** | **说明** |
| ------------------------------ | ------------------------------- | ------------------------------------------------------------------------------------------ |
| `Name`                         | `KSName`                        |                                                                                            |
| `ElementKind`                  | `ClassKind` / `FunctionKind`    |                                                                                            |
| `Modifier`                     | `Modifier`                      |                                                                                            |
| `NestingKind`                  | `ClassKind` / `FunctionKind`    |                                                                                            |
| `AnnotationValueVisitor`       |                                 |                                                                                            |
| `ElementVisitor`               | `KSVisitor`                     |                                                                                            |
| `AnnotatedConstruct`           | `KSAnnotated`                   |                                                                                            |
| `TypeVisitor`                  |                                 |                                                                                            |
| `TypeKind` | `KSBuiltIns` | 对于内置类型，使用 `KSBuiltIns`。对于声明的类型，检查 `KSClassDeclaration`。 |
| `ElementFilter`                | `Collection.filterIsInstance()` |                                                                                            |
| `ElementKindVisitor`           | `KSVisitor`                     |                                                                                            |
| `ElementScanner`               | `KSTopDownVisitor`              |                                                                                            |
| `SimpleAnnotationValueVisitor` | | KSP 中不需要。 |
| `SimpleElementVisitor`         | `KSVisitor`                     |                                                                                            |
| `SimpleTypeVisitor`            |                                 |                                                                                            |
| `TypeKindVisitor`              |                                 |                                                                                            |
| `Types` | `Resolver` / `utils` | 部分 `utils` 工具函数也集成在符号接口中。 |
| `Elements`                     | `Resolver` / `utils`            |                                                                                            |

## 操作详解 {id=details}

以下各表展示如何通过 KSP 执行 Java 注解处理 API 中的各项操作。

> 列出的部分 KSP 函数仍处于实验阶段，包括 `getAnnotationsByType()`、`getJvmCheckedException()`、
> `mapToJvmSignature()` 和 `getDeclarationsFromPackage()`。要使用这些函数，请通过
> `@OptIn(KspExperimental::class)` 选择加入。
>
{style="warning"}

### `AnnotationMirror`

| **Java**            | **KSP 对应项**            |
| ------------------- | ----------------------------- |
| `getAnnotationType` | `ksAnnotation.annotationType` |
| `getElementValues`  | `ksAnnotation.arguments`      |

### `AnnotationValue`

| **Java**   | **KSP 对应项**      |
| ---------- | ----------------------- |
| `getValue` | `ksValueArgument.value` |

### `Element`

| **Java**               | **KSP 对应项**                                                                                               |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `asType` | `ksClassDeclaration.asType(...)` 仅适用于 `KSClassDeclaration`。需要提供类型实参。 |
| `getAnnotation`        | `ksAnnotated.getAnnotationsByType()`                                                                             |
| `getAnnotationMirrors` | `ksDeclaration.annotations`                                                                                      |
| `getEnclosedElements`  | `ksDeclarationContainer.declarations`                                                                            |
| `getEnclosingElement`  | `ksDeclaration.parentDeclaration`                                                                                |
| `getKind` | 根据 `ClassKind` 或 `FunctionKind` 检查并转换类型。 |
| `getModifiers`         | `ksDeclaration.modifiers`                                                                                        |
| `getSimpleName`        | `ksDeclaration.simpleName`                                                                                       |

### `ExecutableElement`

| **Java**            | **KSP 对应项**                                                                                                                                         |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `getDefaultValue` | 对于注解成员，使用 `ksAnnotation.defaultArguments`。 |
| `getParameters`     | `ksFunctionDeclaration.parameters`                                                                                                                         |
| `getReceiverType` | 对于成员函数，使用 `ksFunctionDeclaration.parentDeclaration`。对于扩展函数，使用 `ksFunctionDeclaration.extensionReceiver`。 |
| `getReturnType`     | `ksFunctionDeclaration.returnType`                                                                                                                         |
| `getSimpleName`     | `ksFunctionDeclaration.simpleName`                                                                                                                         |
| `getThrownTypes`    | `resolver.getJvmCheckedException(ksFunctionDeclaration)`                                                                                                   |
| `getTypeParameters` | `ksFunctionDeclaration.typeParameters`                                                                                                                     |
| `isDefault` | 检查父声明是否为接口，并确认函数既非抽象函数（`isAbstract`），也非静态函数（`functionKind`）或私有函数（`isPrivate()`）。 |
| `isVarArgs`         | `ksFunctionDeclaration.parameters.any { it.isVararg }`                                                                                                     |

### `Parameterizable`

| **Java**            | **KSP 对应项**                     |
| ------------------- | -------------------------------------- |
| `getTypeParameters` | `ksDeclaration.typeParameters`         |

### `QualifiedNameable`

| **Java**           | **KSP 对应项**            |
| ------------------ | ----------------------------- |
| `getQualifiedName` | `ksDeclaration.qualifiedName` |

### `TypeElement`

<table>
    <tr>
        <td><b>Java</b></td>
        <td><b>KSP 对应项</b></td>
    </tr>
    <tr>
        <td><code>getEnclosedElements</code></td>
        <td><code>ksClassDeclaration.declarations</code></td>
    </tr>
    <tr>
        <td><code>getEnclosingElement</code></td>
        <td><code>ksClassDeclaration.parentDeclaration</code></td>
    </tr>
    <tr>
        <td><code>getInterfaces</code></td>
<td>

```kotlin
// Resolves each supertype to check whether it's an interface
ksClassDeclaration.superTypes
    .map { it.resolve() }
    .filter { (it.declaration as? KSClassDeclaration)?.classKind == ClassKind.INTERFACE }
```

</td>
    </tr>
    <tr>
        <td><code>getNestingKind</code></td>
        <td>检查 <code>KSClassDeclaration.parentDeclaration</code> 和 <code>inner</code> 修饰符。</td>
    </tr>
    <tr>
        <td><code>getQualifiedName</code></td>
        <td><code>ksClassDeclaration.qualifiedName</code></td>
    </tr>
    <tr>
        <td><code>getSimpleName</code></td>
        <td><code>ksClassDeclaration.simpleName</code></td>
    </tr>
    <tr>
        <td><code>getSuperclass</code></td>
<td>

```kotlin
// Resolves each supertype to find the superclass
ksClassDeclaration.superTypes
    .map { it.resolve() }
    .firstOrNull { (it.declaration as? KSClassDeclaration)?.classKind == ClassKind.CLASS }
```

</td>
    </tr>
    <tr>
        <td><code>getTypeParameters</code></td>
        <td><code>ksClassDeclaration.typeParameters</code></td>
    </tr>
</table>

### `TypeParameterElement`

| **Java**              | **KSP 对应项**                  |
| --------------------- | ----------------------------------- |
| `getBounds`           | `ksTypeParameter.bounds`            |
| `getEnclosingElement` | `ksTypeParameter.parentDeclaration` |
| `getGenericElement`   | `ksTypeParameter.parentDeclaration` |

### `VariableElement`

| **Java**              | **KSP 对应项**                                                  |
| --------------------- | ------------------------------------------------------------------- |
| `getConstantValue` | 不支持。KSP 不允许访问属性的初始化表达式。 |
| `getEnclosingElement` | `ksValueParameter.parentDeclaration`                                |
| `getSimpleName`       | `ksValueParameter.simpleName`                                       |

### `ArrayType`

| **Java**           | **KSP 对应项**                                                                                                                                       |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `getComponentType` | 对于 `Array<T>`，使用 `ksType.arguments.first().type?.resolve()`。对于原始类型数组，`ksType.arguments` 为空，因此应使用 `KSBuiltIns` 中相应的类型。 |

### `DeclaredType`

| **Java**           | **KSP 对应项**                     |
| ------------------ | -------------------------------------- |
| `asElement`        | `ksType.declaration`                   |
| `getEnclosingType` | `ksType.declaration.parentDeclaration` |
| `getTypeArguments` | `ksType.arguments`                     |

### `ExecutableType`

> 函数的 `KSType` 只是一个由 `FunctionN<T1, T2, ..., TN, R>` 系列类型表示的签名。
>
{style="note"}

| **Java**            | **KSP 对应项**                                                                      |
| ------------------- | --------------------------------------------------------------------------------------- |
| `getParameterTypes` | `ksType.declaration.typeParameters`, `ksFunctionDeclaration.parameters.map { it.type }` |
| `getReceiverType`   | `ksFunctionDeclaration.parentDeclaration.asType(...)`                                   |
| `getReturnType`     | `ksType.declaration.typeParameters.last()`                                              |
| `getThrownTypes`    | `resolver.getJvmCheckedException(ksFunctionDeclaration)`                                |
| `getTypeVariables`  | `ksFunctionDeclaration.typeParameters`                                                  |

### `IntersectionType`

| **Java**    | **KSP 对应项**       |
| ----------- | ------------------------ |
| `getBounds` | `ksTypeParameter.bounds` |

### `TypeMirror`

| **Java**  | **KSP 对应项**                                                                            |
| --------- | --------------------------------------------------------------------------------------------- |
| `getKind` | 与 `KSBuiltIns` 中的类型比较，以识别原始类型和 `Unit` 类型。其他类型按声明的类型处理。 |

### `TypeVariable`

| **Java**        | **KSP 对应项**                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------------------- |
| `asElement`     | `ksType.declaration`                                                                                          |
| `getLowerBound` | 不支持。Kotlin 类型参数不能声明下界，KSP 也不支持捕获转换。 |
| `getUpperBound` | `ksTypeParameter.bounds`                                                                                      |

### `WildcardType`

<table>
    <tr>
        <td><b>Java</b></td>
        <td><b>KSP 对应项</b></td>
    </tr>
    <tr>
        <td><code>getExtendsBound</code></td>
<td>

```kotlin
if (ksTypeArgument.variance == Variance.COVARIANT) ksTypeArgument.type else null
```

</td>
    </tr>
    <tr>
        <td><code>getSuperBound</code></td>
<td>

```kotlin
if (ksTypeArgument.variance == Variance.CONTRAVARIANT) ksTypeArgument.type else null
```

</td>
    </tr>
</table>

### `Elements`

<table>
    <tr>
        <td><b>Java</b></td>
        <td><b>KSP 对应项</b></td>
    </tr>
    <tr>
        <td><code>getAllAnnotationMirrors</code></td>
        <td><code>KSDeclaration.annotations</code></td>
    </tr>
    <tr>
        <td><code>getAllMembers</code></td>
        <td><code>ksClassDeclaration.getAllFunctions()</code> 和 <code>ksClassDeclaration.getAllProperties()</code></td>
    </tr>
    <tr>
        <td><code>getBinaryName</code></td>
        <td>没有直接对应项。<code>resolver.mapToJvmSignature()</code> 返回类的 JVM 描述符，例如 <code>Lcom/example/Outer$Inner;</code>，其中包含类的<a href="https://docs.oracle.com/javase/specs/jls/se13/html/jls-13.html#jls-13.1">二进制名称</a>。</td>
    </tr>
    <tr>
        <td><code>getConstantExpression</code></td>
        <td>KSP 提供常量值，无法获取对应的表达式。</td>
    </tr>
    <tr>
        <td><code>getDocComment</code></td>
        <td><code>ksDeclaration.docString</code></td>
    </tr>
    <tr>
        <td><code>getElementValuesWithDefaults</code></td>
        <td><code>ksAnnotation.arguments</code>，包含省略的实参所对应的默认值。</td>
    </tr>
    <tr>
        <td><code>getName</code></td>
        <td><code>resolver.getKSNameFromString()</code></td>
    </tr>
    <tr>
        <td><code>getPackageElement</code></td>
        <td>不支持。要获取包中的声明，请使用 <code>resolver.getDeclarationsFromPackage()</code>。</td>
    </tr>
    <tr>
        <td><code>getPackageOf</code></td>
        <td><code>ksDeclaration.packageName</code></td>
    </tr>
    <tr>
        <td><code>getTypeElement</code></td>
        <td><code>Resolver.getClassDeclarationByName()</code></td>
    </tr>
    <tr>
        <td><code>hides</code></td>
        <td>不支持。</td>
    </tr>
    <tr>
        <td><code>isDeprecated</code></td>
<td>

```kotlin
ksDeclaration.annotations.any {
    it.annotationType.resolve().declaration.qualifiedName?.asString() == Deprecated::class.qualifiedName
}
```

</td>
    </tr>
    <tr>
        <td><code>overrides</code></td>
        <td><code>resolver.overrides()</code></td>
    </tr>
    <tr>
        <td><code>printElements</code></td>
        <td>KSP 的大多数类都提供了基本的 <code>toString()</code> 实现。</td>
    </tr>
</table>

### `Types`
{id="type-operations"}

| **Java**           | **KSP 对应项**                                                                   |
| ------------------ | ------------------------------------------------------------------------------------ |
| `asElement`        | `ksType.declaration`                                                                 |
| `asMemberOf`       | `ksPropertyDeclaration.asMemberOf()` / `ksFunctionDeclaration.asMemberOf()`          |
| `boxedClass` | 无需此操作。 |
| `capture` | 不支持。 |
| `contains`         | `KSType.isAssignableFrom()`                                                          |
| `directSupertypes` | `(ksType.declaration as KSClassDeclaration).superTypes`                              |
| `erasure`          | `ksType.starProjection()`                                                            |
| `getArrayType`     | `ksBuiltIns.arrayType.replace(...)`                                                  |
| `getDeclaredType`  | `ksClassDeclaration.asType(...)`                                                     |
| `getNoType`        | `ksBuiltIns.unitType` / `null`                                                       |
| `getNullType` | 视上下文而定，`KSType.makeNullable()` 可能有用。 |
| `getPrimitiveType` | 无需此操作，请查看 `KSBuiltIns`。 |
| `getWildcardType` | 在需要 `KSTypeArgument` 的地方使用 `Variance`。 |
| `isAssignable`     | `ksType.isAssignableFrom()`                                                          |
| `isSameType`       | `ksType.equals()`                                                                    |
| `isSubsignature`   | `functionTypeA == functionTypeB` / `functionTypeA == functionTypeB.starProjection()` |
| `isSubtype`        | `ksType.isAssignableFrom()`                                                          |
| `unboxedType` | 无需此操作。 |

## 另请参阅 {id=see-also}

* [KSP 如何为 Kotlin 代码建模](ksp-kotlin-model.md)
* [从 kapt 迁移到 KSP](ksp-kapt-migration.md)
* [同时提供 Java 注解处理器及其 KSP 对应实现的示例项目](https://github.com/google/ksp/tree/main/examples/playground/processors/src/main/kotlin)
