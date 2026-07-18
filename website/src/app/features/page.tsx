"use client";

import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import FeatureCard from "@/components/ui/FeatureCard";
import { features } from "@/lib/constants";

export default function FeaturesPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-6xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Features"
          title="Powerful network intelligence"
          description="Brave Trace provides a comprehensive suite of tools for analyzing and understanding network routes."
        />

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, i) => (
            <FeatureCard key={feature.title} {...feature} index={i} />
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
