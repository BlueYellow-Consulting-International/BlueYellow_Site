# -*- coding: utf-8 -*-

HOMEPAGE_ARCH = """<t name="Homepage" t-name="website.homepage">
    <t t-call="website.layout">
        <t t-set="pageName" t-value="'homepage'"/>
        <div id="wrap" class="oe_structure sc-home">
            <section class="sc-hero">
                <div class="sc-container">
                    <div class="sc-hero-grid">

                        <div class="sc-hero-content">
                            <div class="sc-badge">
                                <span class="sc-badge-dot"></span>
                                <span>Сучасне рішення для сучасних консультантів</span>
                            </div>

                            <h1>Платформа для<br/><span>сучасного консалтингу</span></h1>

                            <p class="sc-description">
                                Сучасна SaaS-платформа, яка допомагає консультантам,
                                агенціям та експертам керувати клієнтами, проєктами,
                                завданнями й аналітикою в одному захищеному місці.
                            </p>

                            <div class="sc-actions">
                                <a href="/web/login" class="sc-button sc-button-primary">
                                    Увійти <span>→</span>
                                </a>
                                <a href="/web/signup" class="sc-button sc-button-secondary">
                                    Зареєструватися
                                </a>
                            </div>

                            <div class="sc-benefits">
                                <span><i class="sc-check">✓</i> Безпечно та надійно</span>
                                <span><i class="sc-check">✓</i> Швидко та ефективно</span>
                                <span><i class="sc-check">✓</i> На основі даних</span>
                            </div>
                        </div>

                        <div class="sc-dashboard-wrap">
                            <div class="sc-dashboard">

                                <aside class="sc-sidebar">
                                    <div class="sc-side-brand">
                                        <span class="sc-brand-mark">S</span>
                                        <span>Workspace</span>
                                    </div>

                                    <div class="sc-side-label">MENU</div>

                                    <div class="sc-side-item sc-side-active"><span>▦</span> Dashboard</div>
                                    <div class="sc-side-item"><span>♙</span> Clients</div>
                                    <div class="sc-side-item"><span>▣</span> Projects</div>
                                    <div class="sc-side-item"><span>☑</span> Tasks</div>
                                    <div class="sc-side-item"><span>▥</span> Analytics</div>
                                    <div class="sc-side-item"><span>⚙</span> Settings</div>

                                    <div class="sc-side-bottom">
                                        <span class="sc-avatar">SC</span>
                                        <span>Smart Consulting<small>Workspace</small></span>
                                    </div>
                                </aside>

                                <div class="sc-dashboard-main">
                                    <div class="sc-dashboard-top">
                                        <div>
                                            <strong>Dashboard</strong>
                                            <small>Welcome back to your workspace</small>
                                        </div>
                                        <div class="sc-month">This month <span>⌄</span></div>
                                    </div>

                                    <div class="sc-stat-grid">
                                        <div class="sc-stat-card">
                                            <span>Total Clients</span>
                                            <strong>128</strong>
                                            <small class="sc-positive">↗ 12% <em>vs last month</em></small>
                                        </div>
                                        <div class="sc-stat-card">
                                            <span>Total Projects</span>
                                            <strong>32</strong>
                                            <small class="sc-positive">↗ 8% <em>vs last month</em></small>
                                        </div>
                                        <div class="sc-stat-card">
                                            <span>Total Revenue</span>
                                            <strong>$24,560</strong>
                                            <small class="sc-positive">↗ 18% <em>vs last month</em></small>
                                        </div>
                                        <div class="sc-stat-card">
                                            <span>Tasks Completed</span>
                                            <strong>74%</strong>
                                            <small class="sc-positive">↗ 5% <em>vs last month</em></small>
                                        </div>
                                    </div>

                                    <div class="sc-chart-grid">
                                        <div class="sc-chart-card">
                                            <div class="sc-card-heading">
                                                <strong>Revenue Overview</strong>
                                                <span>This year⌄</span>
                                            </div>

                                            <div class="sc-chart-total">
                                                $24,560 <small>+18.2%</small>
                                            </div>

                                            <div class="sc-chart">
                                                <div class="sc-chart-y">
                                                    <span>$8k</span>
                                                    <span>$6k</span>
                                                    <span>$4k</span>
                                                    <span>$2k</span>
                                                    <span>$0</span>
                                                </div>

                                                <svg viewBox="0 0 520 170" role="img" aria-label="Revenue chart">
                                                    <defs>
                                                        <linearGradient id="scChartFill" x1="0" y1="0" x2="0" y2="1">
                                                            <stop offset="0%" stop-color="#8b5cf6" stop-opacity=".32"/>
                                                            <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0"/>
                                                        </linearGradient>
                                                    </defs>
                                                    <path d="M0 132 L45 116 L90 124 L135 88 L180 99 L225 65 L270 80 L315 48 L360 62 L405 28 L450 42 L520 12 L520 170 L0 170 Z" fill="url(#scChartFill)"/>
                                                    <path d="M0 132 L45 116 L90 124 L135 88 L180 99 L225 65 L270 80 L315 48 L360 62 L405 28 L450 42 L520 12" fill="none" stroke="#9b7bff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
                                                    <g stroke="#ffffff" stroke-opacity=".08" stroke-dasharray="4 5">
                                                        <path d="M0 20 H520 M0 57 H520 M0 94 H520 M0 131 H520"/>
                                                    </g>
                                                </svg>
                                            </div>

                                            <div class="sc-chart-months">
                                                <span>Jan</span><span>Feb</span><span>Mar</span>
                                                <span>Apr</span><span>May</span><span>Jun</span>
                                                <span>Jul</span><span>Aug</span><span>Sep</span>
                                                <span>Oct</span><span>Nov</span><span>Dec</span>
                                            </div>
                                        </div>

                                        <div class="sc-chart-card sc-project-card">
                                            <div class="sc-card-heading">
                                                <strong>Project Status</strong>
                                                <span>•••</span>
                                            </div>

                                            <div class="sc-ring-wrap">
                                                <div class="sc-ring">
                                                    <div>
                                                        <strong>32</strong>
                                                        <small>Total</small>
                                                    </div>
                                                </div>
                                            </div>

                                            <div class="sc-legend">
                                                <div>
                                                    <i class="sc-legend-purple"></i>
                                                    <span>Completed</span>
                                                    <strong>12 <small>37%</small></strong>
                                                </div>
                                                <div>
                                                    <i class="sc-legend-blue"></i>
                                                    <span>In Progress</span>
                                                    <strong>14 <small>44%</small></strong>
                                                </div>
                                                <div>
                                                    <i class="sc-legend-orange"></i>
                                                    <span>On Hold</span>
                                                    <strong>6 <small>19%</small></strong>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <div class="sc-glow"></div>
                        </div>

                    </div>
                </div>
            </section>

            <footer class="sc-footer">
                <div class="sc-container">
                    <span>© 2026 Smart Consulting. All rights reserved.</span>
                    <span class="sc-footer-tags"><span class="sc-footer-tag"><i></i> Secure</span><span class="sc-footer-tag"><i></i> Reliable</span><span class="sc-footer-tag"><i></i> Data-driven</span></span>
                </div>
            </footer>
        </div>
    </t>
</t>"""


def homepage_is_empty(view):
    arch = view.arch or ""
    return "by-hero" not in arch and "oe_empty" in arch


def ensure_homepage_content(env):
    views = env["ir.ui.view"].search([("key", "=", "website.homepage")])
    updated = False

    for view in views:
        if not homepage_is_empty(view):
            continue
        view.arch = HOMEPAGE_ARCH
        updated = True

    return updated