import { expect, test, type Page } from "@playwright/test";
import fixtureResponses from "../server/data/qa_fixture_responses.json" with { type: "json" };

type ApiSession = { csrfToken: string };
type ApiAssessment = { id: string; version: number };
type ApiResult = {
  published_result: number;
  classification: string;
  qer_evaluations: Array<{ relationship_id: string; relationship_state: string }>;
  examination_agenda: Array<{ md_id: string; provenance: Array<{ source_family: string }>; executive_outputs?: Array<{ output_id: string; title: string; executive_sees: string }> }>;
};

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
  await expect(page.getByRole("heading", { name: "A focused view of the payments franchise" })).toBeVisible();
  return page.url();
}

async function submitResponsesThroughProductionApi(page: Page, responses: Record<string, unknown>) {
  const sessionResponse = await page.request.get("/pfi/api/session");
  expect(sessionResponse.ok()).toBe(true);
  const session = await sessionResponse.json() as ApiSession;
  const headers = { "X-PFI-CSRF": session.csrfToken };
  const createResponse = await page.request.post("/pfi/api/assessments", { data: {}, headers });
  expect(createResponse.ok()).toBe(true);
  let assessment = await createResponse.json() as ApiAssessment;
  for (const [constructId, raw] of Object.entries(responses)) {
    const response = typeof raw === "number" ? { state: "numeric", level: raw } : raw;
    const saved = await page.request.put(`/pfi/api/assessments/${assessment.id}/responses/${constructId}`, { data: { response, version: assessment.version }, headers });
    expect(saved.ok()).toBe(true);
    assessment = await saved.json() as ApiAssessment;
  }
  const submitted = await page.request.post(`/pfi/api/assessments/${assessment.id}/submit`, { data: { version: assessment.version }, headers });
  expect(submitted.ok()).toBe(true);
  return { assessment, result: await submitted.json() as ApiResult };
}

async function submitFixtureThroughProductionApi(page: Page) {
  return submitResponsesThroughProductionApi(page, fixtureResponses);
}

test("ordinary completion evaluates QER and presents ES-2 findings through the live shell", async ({ page }) => {
  const { assessment, result } = await submitFixtureThroughProductionApi(page);
  expect(result.qer_evaluations).toHaveLength(23);
  expect(result.qer_evaluations.filter((item: { relationship_state: string }) => item.relationship_state === "Disconnect").map((item: { relationship_id: string }) => item.relationship_id)).toEqual(["CRR43-01", "CRR43-11"]);
  expect(result.examination_agenda.some((item: { provenance: Array<{ source_family: string }> }) => item.provenance.some((source) => source.source_family === "ES-2"))).toBe(true);
  await page.goto(`results/${assessment.id}`);
  await expect(page.locator(".illustrative-overall strong")).toContainText(String(result.published_result));
  await expect(page.getByText(result.classification, { exact: true })).toBeVisible();
  await expect(page.locator(".illustrative-observations article")).toHaveCount(3);
  await page.getByRole("link", { name: "View all findings →" }).click();
  await expect(page.locator(".agenda-list article")).toHaveCount(result.examination_agenda.length);
  await expect(page.locator(".agenda-list")).toContainText("CRR43-01");
});

test("directional CRR43-02 and CRR43-19 outputs render exact approved executive language", async ({ page }) => {
  const responses = Object.fromEntries(Object.keys(fixtureResponses).map((constructId) => [constructId, 2]));
  Object.assign(responses, { CP4: 3, CP5: 3, PE5: 3, CG6: 0 });
  const { assessment, result } = await submitResponsesThroughProductionApi(page, responses);
  const md7 = result.examination_agenda.find((item) => item.md_id === "MD43-007")!;
  const md8 = result.examination_agenda.find((item) => item.md_id === "MD43-008")!;
  expect(md7.executive_outputs?.map((item) => item.output_id)).toEqual(["QERO-02-D02", "QERO-02-D03"]);
  expect(md8.executive_outputs?.map((item) => item.output_id)).toEqual(["QERO-19-D02", "QERO-19-D03"]);

  await page.goto(`results/${assessment.id}/agenda`);
  await expect(page.getByText("Adoption evidence is established without comparable migration enablement.", { exact: true }).first()).toBeVisible();
  await expect(page.getByText("Client-friction evidence is established without comparable migration enablement.", { exact: true })).toBeVisible();
  await expect(page.getByText("Access/connectivity fit is established without comparable migration enablement.", { exact: true }).first()).toBeVisible();
  await expect(page.getByText("Friction-to-adoption relationship", { exact: true })).toHaveCount(0);
  await expect(page.getByText("Access-fit-to-adoption relationship", { exact: true })).toHaveCount(0);
});

test("complete governed journey persists and exposes the full agenda and canonical PDF", async ({ page, context }) => {
  const runtimeErrors: string[] = [];
  page.on("pageerror", (error) => runtimeErrors.push(error.message));
  page.on("console", (message) => { if (message.type() === "error") runtimeErrors.push(message.text()); });
  const resultUrl = await completeAssessment(page, 0);
  await expect(page.getByText("Reactive", { exact: true })).toBeVisible();
  await expect(page.locator(".illustrative-profile > div")).toHaveCount(8);
  await expect(page.locator(".illustrative-observations article")).toHaveCount(3);
  await expect(page.getByRole("link", { name: "View all findings →" })).toBeVisible();
  expect(await page.evaluate(() => window.scrollY)).toBe(0);
  await page.reload();
  await expect(page.getByRole("heading", { name: "A focused view of the payments franchise" })).toBeVisible();

  await page.getByRole("link", { name: "View all findings →" }).click();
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
    for (const url of [resultUrl, agendaUrl, reportUrl]) {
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
  await expect(page.getByText("No examination findings were generated.")).toBeVisible();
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
