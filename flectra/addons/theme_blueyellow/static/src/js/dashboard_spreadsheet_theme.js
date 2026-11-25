/** @flectra-module **/
import * as spreadsheet from "@flectra/o-spreadsheet";

const { ChartJsComponent, ScorecardChart } = spreadsheet.components;
const RendererPlugin = spreadsheet.registries.featurePluginRegistry.get("grid renderer");

const originalDrawGlobalBackground = RendererPlugin.prototype.drawGlobalBackground;

RendererPlugin.prototype.drawGlobalBackground = function (renderingContext) {
    if (!this.getters.isDashboard()) {
        return originalDrawGlobalBackground.call(this, renderingContext);
    }

    const { ctx } = renderingContext;
    const { width, height } = this.getters.getSheetViewDimensionWithHeaders();
    const gradient = ctx.createLinearGradient(0, 0, width, height);

    gradient.addColorStop(0, "#172a42");
    gradient.addColorStop(1, "#0b1423");

    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, width + 100, height + 100);
};

const originalChartBackground = Object.getOwnPropertyDescriptor(
    ChartJsComponent.prototype,
    "background"
);

Object.defineProperty(ChartJsComponent.prototype, "background", {
    get() {
        return this.env.model.getters.isDashboard()
            ? "#172a42"
            : originalChartBackground.get.call(this);
    }
});

const scorecardRuntimeCache = new WeakMap();
const originalScorecardRuntime = Object.getOwnPropertyDescriptor(
    ScorecardChart.prototype,
    "runtime"
);

Object.defineProperty(ScorecardChart.prototype, "runtime", {
    get() {
        const runtime = originalScorecardRuntime.get.call(this);

        if (!this.env.model.getters.isDashboard()) {
            return runtime;
        }

        let themed = scorecardRuntimeCache.get(runtime);

        if (!themed) {
            themed = {
                ...runtime,
                background: "#172a42",
                fontColor: "#e5edf9"
            };
            scorecardRuntimeCache.set(runtime, themed);
        }

        return themed;
    }
});

function applyDashboardChartTheme(chartData) {
    if (!chartData) return;

    const config = chartData.chartJsConfig || chartData;
    const options = config.options;

    if (!options) return;

    if (options.scales) {
        Object.keys(options.scales).forEach(function (key) {
            const axis = options.scales[key];

            axis.ticks = Object.assign({}, axis.ticks, {
                color: "#dce8f8"
            });

            axis.grid = Object.assign({}, axis.grid, {
                color: "rgba(143,185,232,0.18)"
            });
        });
    }

    if (options.plugins && options.plugins.legend) {
        options.plugins.legend.labels = Object.assign(
            {},
            options.plugins.legend.labels,
            { color: "#dce8f8" }
        );
    }
}

const originalCreateChart = ChartJsComponent.prototype.createChart;

ChartJsComponent.prototype.createChart = function (chartData) {
    if (this.env.model.getters.isDashboard()) {
        applyDashboardChartTheme(chartData);
    }

    return originalCreateChart.call(this, chartData);
};

const originalUpdateChartJs = ChartJsComponent.prototype.updateChartJs;

ChartJsComponent.prototype.updateChartJs = function (chartData) {
    if (this.env.model.getters.isDashboard()) {
        applyDashboardChartTheme(chartData);
    }

    return originalUpdateChartJs.call(this, chartData);
};