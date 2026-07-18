"use client";

import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import CommandCard from "@/components/ui/CommandCard";
import { commands } from "@/lib/constants";

export default function CommandsPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Commands"
          title="Command Reference"
          description="Complete reference for all Brave Trace CLI commands."
        />

        <div className="space-y-8">
          {commands.map((command, i) => (
            <CommandCard key={command.name} {...command} index={i} />
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
