import { BarChart3, Flag } from "lucide-react";
import type { LucideIcon } from "lucide-react";

export type ProductStatus = "active" | "placeholder";

export type ProductNavItem = {
  key: string;
  name: string;
  description: string;
  path: string;
  status: ProductStatus;
  icon: LucideIcon;
};

export const products: ProductNavItem[] = [
  {
    key: "analytics",
    name: "Analytics",
    description: "Event trends and product usage analysis.",
    path: "/analytics",
    status: "active",
    icon: BarChart3
  },
  {
    key: "feature_flags",
    name: "Feature Flags",
    description: "Configure and evaluate feature flags.",
    path: "/feature_flags",
    status: "placeholder",
    icon: Flag
  }
];
