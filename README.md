# SauceDemo UI 自动化测试（Playwright + POM）

[![ui-tests](https://github.com/dkvk172/saucedemo-ui-tests/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/dkvk172/saucedemo-ui-tests/actions/workflows/ui-tests.yml)

基于 Python + Playwright + pytest 的 UI 自动化测试项目，对 https://www.saucedemo.com 的登录、商品列表与排序、购物车、结算主流程、访问控制与登出进行验证。

## 特点

- 25 条用例；POM 分层（BasePage + LoginPage / InventoryPage / CartPage）
- session 级 `storage_state` 复用登录态：按浏览器隔离状态文件，校验 5 分钟 TTL 与 `session-username` cookie 过期时间，失效自动回退 UI 登录并回写
- 失败自动保留 trace 与截图；CI 额外保留视频（`--video=retain-on-failure`）
- CI：GitHub Actions 三引擎矩阵（Chromium / Firefox / WebKit），pip 与浏览器缓存，失败重试 1 次，nightly 定时回归

## 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium firefox webkit
.\run-tests.ps1 -q --browser=chromium
```

`run-tests.ps1` 会把 TEMP/TMP 指向项目 `.tmp`，避免本机临时目录不可用；CI 中直接运行 `python -m pytest`。

## 目录

```text
pages/     页面对象（BasePage / Login / Inventory / Cart）
tests/     用例 + conftest（登录态复用、页面夹具）
.github/   GitHub Actions workflow 与 PR 模板
```

## CI

- workflow：`.github/workflows/ui-tests.yml`
- 触发：push main / PR / 手动 / 每晚 23:30（北京时间）
- 失败时下载 `test-results/ui-<browser>-<attempt>`，内含 trace、截图、视频

## 已知限制

- 依赖公网 saucedemo，网络抖动会影响结果
- 不做像素级视觉断言
- 跨浏览器兼容性以 CI 矩阵结果为准