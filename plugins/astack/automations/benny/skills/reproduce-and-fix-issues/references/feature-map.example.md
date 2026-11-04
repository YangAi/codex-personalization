# 功能地图示例 <a id="feature-map-example"></a>

映射 Benny 可能复现的每项用户可见功能。操作应用前，阅读相关章节。地图保持用户视角。内部实现和当前代码路径应在运行时发现，而不是在这里固定。

将本文件复制到 `.cursor/automations/benny/` 之外，例如 `.cursor/benny/feature-map.md`，并将 `control.feature_map_path` 指向副本。包刷新不得覆盖它。

## 每项功能的模板 <a id="per-feature-template"></a>

### `<feature name>`

`<one-line user-visible purpose>`

#### 用户如何到达 <a id="how-a-user-gets-there"></a>

- 点击路径：`<screen> -> <menu, tab, or panel> -> <control>`
- 键盘快捷键：`<shortcut or none>`

#### 控制适配器如何操作 <a id="how-the-control-adapter-drives-it"></a>

- 使用 `<adapter action>`，传入 `<inputs>`，应出现 `<visible result>`。
- 重置：`<how the adapter returns to a fresh state>`。

#### 稳定选择器 <a id="stable-selectors"></a>

- `<role and accessible name>`
- `<ARIA relationship>`
- `<data-component or purpose-named data attribute>`

绝不使用生成的 CSS 或 StyleX 类、动态 hash、子元素索引或脆弱的 DOM 位置。

#### 需要覆盖的状态 <a id="states-to-exercise"></a>

- 默认、悬停、键盘焦点可见、激活、禁用
- 加载、空、错误
- 选中、打开、展开
- `<relevant feature-specific variants>`

标明不适用的状态。

#### 前置条件与设置 <a id="preconditions-and-setup"></a>

- 身份验证：`<account state>`
- 数据：`<fixture>`
- 权限：`<role>`
- 标志：`<flag or none>`
- 服务：`<required availability>`

#### 证据与交叉检查 <a id="evidence-and-cross-check"></a>

- 截图：`<app identity, feature, and discriminating state>`
- 视频：`<entry path, interaction, and final state>`
- 交叉检查：`<read-only state or value that confirms the UI>`

#### 易错点 <a id="gotchas"></a>

- `<known dead end or wrong surface>`
- `<safe environment translation>`

## 虚构示例 <a id="fictional-example"></a>

以下功能属于一个虚构的任务应用。它们是示例，不是 Benny 必须具备的功能。

### 登录 <a id="sign-in"></a>

让用户进入任务应用。

#### 用户如何到达 <a id="how-a-user-gets-there-1"></a>

- 打开应用，选择 `Sign in`。没有快捷键。

#### 控制适配器如何操作 <a id="how-the-control-adapter-drives-it-1"></a>

- `open_app`、`click Sign in`、`fill credentials` 和 `click Continue` 应打开条目列表。
- 退出登录并清除一次性会话，以完成重置。

#### 稳定选择器 <a id="stable-selectors-1"></a>

- 按钮 `Sign in`，文本框 `Email` 和 `Password`，`data-component="sign-in-form"`

#### 需要覆盖的状态 <a id="states-to-exercise-1"></a>

- 默认、键盘焦点可见、提交中、禁用、加载、错误

#### 前置条件与设置 <a id="preconditions-and-setup-1"></a>

- 一次性账号及可用的身份验证服务

#### 证据与交叉检查 <a id="evidence-and-cross-check-1"></a>

- 录制从着陆页到条目列表的过程。只读检查会话状态。

#### 易错点 <a id="gotchas-1"></a>

- 营销页面不是正确操作界面。身份验证服务缺失属于阻塞。

### 条目列表与详情 <a id="item-list-and-detail"></a>

让用户浏览并打开条目。

#### 用户如何到达 <a id="how-a-user-gets-there-2"></a>

- 打开 `Items` 标签页，再选择一行。

#### 控制适配器如何操作 <a id="how-the-control-adapter-drives-it-2"></a>

- `select_tab Items` 和 `click <fixture item>` 应打开对应详情。
- 关闭详情并清除选择，以完成重置。

#### 稳定选择器 <a id="stable-selectors-2"></a>

- 名为 `Items` 的标签页和列表，以 fixture 命名的行，`data-component="item-detail"`

#### 需要覆盖的状态 <a id="states-to-exercise-2"></a>

- 加载、空、错误、选中、打开、展开

#### 前置条件与设置 <a id="preconditions-and-setup-2"></a>

- 具名 fixture 条目、读取权限、可用的条目服务

#### 证据与交叉检查 <a id="evidence-and-cross-check-2"></a>

- 展示选择过程及匹配的详情标题。检查选中条目的 ID。

#### 易错点 <a id="gotchas-2"></a>

- 搜索结果可能看起来相似，但使用不同路径。

### 条目编辑器 <a id="item-editor"></a>

让用户创建或编辑条目。

#### 用户如何到达 <a id="how-a-user-gets-there-3"></a>

- 从详情选择 `Edit`，或从列表选择 `New item`。

#### 控制适配器如何操作 <a id="how-the-control-adapter-drives-it-3"></a>

- `click Edit`、`fill <field>` 和 `click Save` 应更新详情。
- 恢复 fixture，以完成重置。

#### 稳定选择器 <a id="stable-selectors-3"></a>

- 按钮 `Edit`、`New item`、`Save`，表单 `Item editor`，与标签关联的字段

#### 需要覆盖的状态 <a id="states-to-exercise-3"></a>

- 默认、键盘焦点可见、已修改、验证中、禁用、保存中、错误、成功

#### 前置条件与设置 <a id="preconditions-and-setup-3"></a>

- 可编辑 fixture、写权限、可用的保存服务

#### 证据与交叉检查 <a id="evidence-and-cross-check-3"></a>

- 展示字段变化直到详情更新的过程。只读检查存储的条目值。

#### 易错点 <a id="gotchas-3"></a>

- 不要注入表单状态。只读详情字段不是编辑器。

### 设置 <a id="settings"></a>

让用户更改个人偏好。

#### 用户如何到达 <a id="how-a-user-gets-there-4"></a>

- 打开个人资料菜单，再选择 `Settings`。

#### 控制适配器如何操作 <a id="how-the-control-adapter-drives-it-4"></a>

- `open_menu Profile`、`click Settings` 和 `toggle <preference>` 应更新控件。
- 恢复初始偏好，以完成重置。

#### 稳定选择器 <a id="stable-selectors-4"></a>

- 按钮 `Profile`，菜单项 `Settings`，区域 `Settings`，按用途命名的偏好属性

#### 需要覆盖的状态 <a id="states-to-exercise-4"></a>

- 关闭、打开、选中、键盘焦点可见、禁用、加载、错误

#### 前置条件与设置 <a id="preconditions-and-setup-4"></a>

- 已登录测试账号、已知偏好、可用的偏好服务

#### 证据与交叉检查 <a id="evidence-and-cross-check-4"></a>

- 展示菜单路径和最终控件状态。只读检查偏好值。

#### 易错点 <a id="gotchas-4"></a>

- 操作系统设置属于另一个操作界面。

## 完整性检查清单 <a id="completeness-checklist"></a>

- 每项可复现的用户可见功能都有独立章节。
- 每节都指定用户路径、适配器操作和重置方法。
- 选择器使用角色、名称、ARIA、稳定组件标记或按用途命名的属性。
- 没有选择器使用生成的类或 DOM 位置。
- 覆盖相关交互、加载、空、错误、选中和展开状态。
- 身份验证、fixture、权限、标志和服务均明确。
- 截图、视频及底层交叉检查要求均明确。
- 列出错误操作界面、死路和安全的环境转换。
- 实现细节仍留待运行时发现。
