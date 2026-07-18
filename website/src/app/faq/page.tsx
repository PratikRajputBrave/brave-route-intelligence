"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ChevronDown } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import { faqItems } from "@/lib/constants";
import { cn } from "@/lib/utils";

function FaqItem({ question, answer, index }: { question: string; answer: string; index: number }) {
  const [open, setOpen] = useState(false);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.4, delay: index * 0.06 }}
      className="rounded-2xl border border-border bg-card overflow-hidden transition-all hover:border-primary/20"
    >
      <button
        onClick={() => setOpen(!open)}
        className="flex items-center justify-between w-full p-6 text-left"
        aria-expanded={open}
      >
        <span className="font-heading text-base font-semibold text-foreground pr-4">
          {question}
        </span>
        <ChevronDown
          size={18}
          className={cn(
            "text-secondary shrink-0 transition-transform duration-200",
            open && "rotate-180"
          )}
        />
      </button>
      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: "auto", opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.2 }}
            className="overflow-hidden"
          >
            <div className="px-6 pb-6 pt-0">
              <p className="text-sm text-secondary leading-relaxed">
                {answer}
              </p>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}

export default function FaqPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-3xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="FAQ"
          title="Frequently Asked Questions"
          description="Find answers to common questions about Brave Trace."
        />

        <div className="space-y-4">
          {faqItems.map((item, i) => (
            <FaqItem key={i} {...item} index={i} />
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
