# TypeScript 模式

`SKILL.md` 各条规则的代码示例。底层原则与语言无关。参见 **type-system-discipline** 和 **boundary-discipline** 原则技能。

## 品牌类型

为基础类型加品牌，避免混用。在边界验证一次，下游代码信任类型。

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* 输入已受信任 */
}
```

遵循 `readonly __brand: 'X'` 结构，不要发明新约定。

## 可辨识联合

使用字面量判别字段建模变体。所有变体共享字段名，各自的值唯一，让不可能组合无法表达。

```ts
// 不要这样做。布尔值加可选字段允许矛盾状态存在。
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// 应这样做。只存在有效状态。
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

选择一个判别字段名（`kind`、`type`、`tag`），坚持使用。

## 构造式建模

用全部合法的组成部分构建类型，而不是用运行时检查约束宽松类型。

通过可变长元组表达非空：

```ts
type NonEmpty<T> = [T, ...T[]];

// 不要这样做：T[] 加上每个调用者都必须重复的长度检查
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}

// 应这样做：该类型不可能有空值
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

普通 `T[]` 进入时，用守卫收窄一次。随后这个事实随类型传递：

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

用成对元素表达偶数长度：

```ts
type Pairs<T> = [T, T][];
```

用起点加时长表达时间区间，需要时推导终点。业务要求时长为有限的非负数时，在创建区间时校验：

```ts
type TimeRange = { readonly start: Date; readonly durationMs: number };

function createTimeRange(start: Date, durationMs: number): TimeRange {
  if (!Number.isFinite(durationMs) || durationMs < 0) {
    throw new RangeError("时长必须是有限的非负数");
  }
  return { start, durationMs };
}
```

这里的保证来自 `createTimeRange`。`number` 本身允许负数，直接构造对象也可以绕过这个函数。调用方拿到经该函数创建的区间时，可以复用已验证的时长。反序列化得到的原始值应在读取边界解析，并通过同一创建路径进入业务逻辑。

## 最简单的全定义类型

不要加强所有类型。每个操作对所有有效输入都有定义时，保留 `T[]`：

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] 得到 0，没有问题
```

宽松类型迫使使用处说谎时，再加强类型。迹象包括 `!`、`arr[0] as T`，以及‘本不该发生’的 throw：

```ts
// 不要这样做：将部分输入无定义的问题瞒过编译器
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// 应这样做：加强输入类型，断言随之消失
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

将结果放宽为 `Session | undefined`，是另一种对所有输入都有定义的签名。

## 优先 `unknown` 而非 `any`

外部数据始终是 `unknown`，使用前先收窄。

```ts
// 不要这样做
function handle(input: any) {
  return input.foo.bar;
}

// 应这样做
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // 已收窄，编译器验证访问
  }
}
```

外部来源包括 RPC 载荷、`JSON.parse`、`postMessage`、IPC、文件内容、环境变量、数据库结果。

## schema 先于手写守卫

为外部数据手写逐属性类型守卫前，先寻找仓库的运行时 schema 库和已有 schema。让一份 schema 负责验证，并从中推导 TypeScript 类型。不要同时维护可能各自漂移的 schema、重复接口和守卫。

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

失败是预期分支时使用 `safeParse`。仓库使用其他 schema 库时，使用等价的类型推导辅助工具。不要为一个守卫增加新 schema 依赖。本规则优先使用代码库已经信任的 schema 系统。

## 不使用 `as` 转换

每个 `as` 都是潜在运行时崩溃。只有类型系统验证了主张后，才转换。

```ts
import { z } from "zod";

// 不要这样做
const user = data as User;

// 不要这样做
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// 应这样做
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

类型先存在时，给验证器标注其证明的类型。这样，验证器证明的内容少于类型要求时，编译器会拒绝。从下面对象中删除 `name`，赋值就无法编译。

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

从已有代码中重构移除 `as` 时，查明 TypeScript 无法推导的原因：

- 缺少判别字段：添加一个，改用可辨识联合。
- 来源类型过宽（例如 `Record<string, unknown>`）：收窄。
- 边界没有类型：用负责该结构的 schema 解析。只有不存在 schema 时才新增。
- 确实无法表达：使用品牌类型或 `satisfies`。

## 类型收窄顺序

从最佳选择到最后手段：

1. **可辨识联合 switch / if。**编译器自动收窄。
2. **`in` 运算符。**`"key" in obj` 收窄为包含该键的变体。
3. **`typeof` / `instanceof`。**用于基础类型和类实例。
4. **用户定义类型守卫。**上述方法不足时使用。
5. **`as` 转换。**仅在验证后使用。

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // 收窄为圆
  return s.width * s.height; // 收窄为矩形
}
```

## 类型守卫

守卫必须实际验证其声称的事实。说谎的守卫比 `as` 更糟。

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

能用判别字段收窄时优先使用。

## 穷尽性

在 default 分支中，将判别值赋给一个 `never` 类型的局部变量。

```ts
// 返回值的 switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// 无返回值的 switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

返回值的 switch 使用 return 风格，语句型 switch 使用 void 风格。

## 优先 `satisfies` 而非 `as`

`satisfies` 验证值而不拓宽字面量类型。

```ts
// 不要这样做。拓宽后会丢失字面量类型。
const config = { theme: "dark", cols: 3 } as Config;

// 应这样做。既验证，又保留字面量类型。
const config = { theme: "dark", cols: 3 } satisfies Config;
// config.theme 是 "dark"（字面量），不是 string
```

## 边界验证

在数据进入时解析格式和值域，后续只复用仍然成立的保证。参见 [Boundary Discipline](../../principle-boundary-discipline/SKILL.md)。

- **线上协议格式**（proto、JSON-RPC）：使用 `ignoreUnknownFields` 解析，让向前兼容的改动不破坏旧客户端。
- **持久化 JSON：**使用有版本的 blob，在解析外围加 try/catch。
- **同一约束仍有保证时，省去重复校验。** 异步操作后若依赖可变状态，在操作生效时由负责该状态的模块判断。

## 从 schema 派生类型

已有 `.proto`、OpenAPI 规格、GraphQL schema 或数据库迁移定义结构时，从生成类型派生，不要重复声明。

```ts
// 不要这样做。重复的结构会在 schema 改变时漂移。
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// 应这样做。从生成的 schema 类型派生。
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

写新接口前，先考虑 `Pick`、`Omit`、`Parameters`、`ReturnType`、`Awaited`、`typeof`。

## 对象参数

```ts
// 不要这样做。交换两个参数，仍能编译。
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// 应这样做。不依赖顺序，含义通过命名自解释。
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

热点路径跳过此规则：逐帧渲染、分词器、解析器，以及紧密循环中任何分配成本重要的部分。
