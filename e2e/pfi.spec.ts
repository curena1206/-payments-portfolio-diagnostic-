import { expect, test, type Page } from "@playwright/test";

async function expectNoHorizontalOverflow(page: Page) {
  const sizes = await page.evaluate(() => ({
    scroll: document.documentElement.scrollWidth,
    client: document.documentElement.clientWidth,
    offenders: Array.from(document.querySelectorAll<HTMLElement>("body *"))
      .map((element) => ({ tag: element.tagName, className: element.className, right: Math.round(element.getBoundingClientRect().right), width: element.scrollWidth }))
      .filter((element) => element.right > document.documentElement.clientWidth || element.width > document.documentElement.clientWidth)
      .slice(0, 5),
  }));
  expect(sizes.scroll, `${page.url()} ${JSON.stringify(sizes.offenders)}`).toBeLessThanOrEqual(sizes.client);
}

async function completeAssessment(page: Page, optionIndex: number) {
  await page.goto("./");
  await page.getByRole("link", { name: "Begin assessment" }).click();
  await expect(page.getByText("Question 1 of 43", { exact: true })).toBeVisible();
  for (let index = 0; index < 43; index += 1) {
    const radios = page.getByRole("radio");
    await expect(radios).toHaveCount(6);
    const savedResponse = page.waitForResponse((response) => response.request().method() === "PUT" && response.url().includes("/responses/"));
    await radios.nth(optionIndex).focus();
    await page.keyboard.press("Space");
    const choiceDialog = page.getByRole("dialog", { name: "How should this response be recorded?" });
    if (await choiceDialog.isVisible().catch(() => false)) {
      await choiceDialog.getByRole("button", { name: "Record as capability" }).click();
    }
    expect((await savedResponse).ok()).toBe(true);
    await expect(page.getByText("✓ Saved", { exact: true })).toBeVisible();
    await expect(page.getByRole("radio").nth(optionIndex)).toBeChecked();
    if (index < 42) {
      const next = page.getByRole("button", { name: "Next →", exact: true });
      await expect(next).toBeEnabled();
      await expect(async () => {
        await next.click();
        await expect(page.getByText(`Question ${index + 2} of 43`, { exact: true })).toBeVisible({ timeout: 2_000 });
      }).toPass({ timeout: 10_000 });
    }
  }
  const complete = page.getByRole("button", { name: "Complete assessment" });
  await expect(complete).toBeEnabled();
  await complete.click();
  await expect(page.getByRole("heading", { name: "Your portfolio result" })).toBeVisible();
  return page.url();
}

test("complete governed journey persists and exposes drill-down, agenda and canonical PDF", async ({ page, context }) => {
  const runtimeErrors: string[] = [];
  page.on("pageerror", (error) => runtimeErrors.push(error.message));
  page.on("console", (message) => { if (message.type() === "error") runtimeErrors.push(message.text()); });
  const resultUrl = await completeAssessment(page, 0);
  await expect(page.getByText("Reactive", { exact: true })).toBeVisible();
  await expect(page.locator(".profile-row")).toHaveCount(8);
  expect(await page.evaluate(() => window.scrollY)).toBe(0);
  await expect(page.locator(".signal-grid a")).toHaveCount(86);
  await expect(page.getByText(/ES-1S · Level 0 ·/)).toHaveCount(43);
  await expect(page.getByText(/ES-1U · Level 0 ·/)).toHaveCount(43);
  await page.reload();
  await expect(page.getByRole("heading", { name: "Your portfolio result" })).toBeVisible();

  await page.locator(".profile-row").first().click();
  await expect(page.getByText("Governed response evidence")).toBeVisible();
  await expect(page.getByText("Client payment needs and workflows are not captured in a way that gives the franchise a reliable view of what clients are trying to accomplish.", { exact: true })).toBeVisible();
  const dimensionUrl = page.url();
  await page.goBack(); await expect(page).toHaveURL(resultUrl);
  await page.goForward(); await expect(page.getByText("Governed response evidence")).toBeVisible();

  await page.getByRole("link", { name: "Examination Agenda" }).click();
  await expect(page.getByRole("heading", { name: "Questions for deeper examination" })).toBeVisible();
  await expect(page.locator(".agenda-list article").first()).toBeVisible();
  const agendaUrl = page.url();
  await page.getByRole("link", { name: "Detailed Report" }).click();
  await expect(page.getByRole("heading", { name: "The same result, ready to carry forward" })).toBeVisible();
  const reportUrl = page.url();
  const assessmentId = resultUrl.split("/").filter(Boolean).at(-1)!;
  const response = await context.request.get(`/pfi/api/results/${assessmentId}/report.pdf`);
  expect(response.ok()).toBe(true);
  expect(response.headers()["content-type"]).toBe("application/pdf");
  expect((await response.body()).subarray(0, 4).toString()).toBe("%PDF");

  for (const width of [320, 375, 768, 1280]) {
    await page.setViewportSize({ width, height: 900 });
    for (const url of [resultUrl, dimensionUrl, agendaUrl, reportUrl]) {
      await page.goto(url);
      await expectNoHorizontalOverflow(page);
    }
  }
  expect(runtimeErrors).toEqual([]);
});

test("incomplete state blocks progress and keyboard selection remains native", async ({ page }) => {
  await page.goto("assessment");
  const next = page.getByRole("button", { name: "Next →", exact: true });
  await expect(next).toBeDisabled();
  const first = page.getByRole("radio").first();
  const savedResponse = page.waitForResponse((response) => response.request().method() === "PUT" && response.url().includes("/responses/"));
  await first.focus(); await page.keyboard.press("Space");
  await expect(first).toBeChecked(); await expect(next).toBeEnabled();
  expect((await savedResponse).ok()).toBe(true);
  await expect(page.getByText("✓ Saved", { exact: true })).toBeVisible();
  await page.reload();
  await expect(page.getByText("Question 2 of 43", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "← Previous", exact: true }).click();
  await expect(page.getByRole("radio").first()).toBeChecked();
  await expect(page.getByRole("button", { name: "Next →", exact: true })).toBeEnabled();
  await expect(page.getByText("✓ Saved", { exact: true })).toBeVisible();
});

test("approved homepage preview progresses to illustrative result and assessment", async ({ page }) => {
  await page.goto("./");
  await expect(page.getByRole("heading", { name: "Payments growth can hide as much as it reveals." })).toBeVisible();
  await page.getByRole("link", { name: "View illustrative result →" }).click();
  await expect(page).toHaveURL(/\/pfi\/illustrative-results$/);
  await expect(page.getByText("Preview values are illustrative and were not generated by the PFI assessment.", { exact: true })).toBeVisible();
  await page.getByRole("link", { name: "Begin assessment →" }).click();
  await expect(page).toHaveURL(/\/pfi\/assessment$/);
  await expect(page.getByText("Question 1 of 43", { exact: true })).toBeVisible();
});

test("tallest governed assessment screen fits 1366 by 768 without page scrolling", async ({ page }) => {
  await page.setViewportSize({ width: 1366, height: 768 });
  await page.goto("assessment");
  for (let index = 0; index < 10; index += 1) {
    const savedResponse = page.waitForResponse((response) => response.request().method() === "PUT" && response.url().includes("/responses/"));
    await page.getByRole("radio").first().focus();
    await page.keyboard.press("Space");
    expect((await savedResponse).ok()).toBe(true);
    await page.getByRole("button", { name: "Next →", exact: true }).click();
  }
  await expect(page.getByText("Question 11 of 43", { exact: true })).toBeVisible();
  await expect(page.getByRole("heading", { name: /regulatory and compliance requirements turned into specific product and operating requirements/i })).toBeVisible();
  await expect(page.getByRole("radio")).toHaveCount(6);
  await expect(page.getByRole("button", { name: "← Previous", exact: true })).toBeVisible();
  await expect(page.getByRole("button", { name: "Next →", exact: true })).toBeVisible();
  const fit = await page.evaluate(() => ({
    scrollHeight: document.documentElement.scrollHeight,
    clientHeight: document.documentElement.clientHeight,
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(fit.scrollHeight).toBeLessThanOrEqual(fit.clientHeight);
  expect(fit.scrollWidth).toBeLessThanOrEqual(fit.clientWidth);
});

test("a materially different complete response set produces a different live result", async ({ page }) => {
  const runtimeErrors: string[] = [];
  page.on("pageerror", (error) => runtimeErrors.push(error.message));
  page.on("console", (message) => { if (message.type() === "error") runtimeErrors.push(message.text()); });
  await completeAssessment(page, 5);
  await expect(page.getByText("100", { exact: true }).first()).toBeVisible();
  await expect(page.getByText("Strategic", { exact: true })).toBeVisible();
  expect(runtimeErrors).toEqual([]);
});

for (const width of [320, 375, 768, 1280]) {
  test(`responsive shell has no horizontal overflow at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    await page.goto("./");
    await expect(page.getByRole("heading", { name: /Payments growth/ })).toBeVisible();
    await expectNoHorizontalOverflow(page);
    await page.goto("assessment");
    await expect(page.getByText("Question 1 of 43", { exact: true })).toBeVisible();
    await expectNoHorizontalOverflow(page);
  });
}
