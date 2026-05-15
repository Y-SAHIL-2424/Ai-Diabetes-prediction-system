import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { BrowserRouter } from "react-router-dom";
import Landing from "./pages/Landing";

test("renders landing product name", () => {
  render(
    <BrowserRouter>
      <Landing />
    </BrowserRouter>
  );
  expect(screen.getAllByText(/DiaCare AI/i).length).toBeGreaterThan(0);
});
