"use client";

import { useState, useEffect, useRef } from "react";
import { motion } from "framer-motion";
import { terminalLines } from "@/lib/constants";

export default function AnimatedTerminal() {
  const [visibleLines, setVisibleLines] = useState<number>(0);
  const [isTyping, setIsTyping] = useState(false);
  const [commandText, setCommandText] = useState("");
  const [started, setStarted] = useState(false);
  const terminalRef = useRef<HTMLDivElement>(null);

  const fullCommand = terminalLines[0]?.text || "";

  useEffect(() => {
    if (!started) return;

    // Type the command character by character
    if (commandText.length < fullCommand.length) {
      setIsTyping(true);
      const timeout = setTimeout(() => {
        setCommandText(fullCommand.slice(0, commandText.length + 1));
      }, 40 + Math.random() * 30);
      return () => clearTimeout(timeout);
    }

    // Command fully typed, start showing output lines
    if (commandText.length === fullCommand.length && visibleLines === 0) {
      setIsTyping(false);
      const timeout = setTimeout(() => {
        setVisibleLines(1);
      }, 400);
      return () => clearTimeout(timeout);
    }
  }, [commandText, fullCommand, started, visibleLines]);

  useEffect(() => {
    if (!started || visibleLines === 0) return;
    if (visibleLines >= terminalLines.length) return;

    const currentLine = terminalLines[visibleLines];
    const prevLine = terminalLines[visibleLines - 1];
    const delay = currentLine
      ? currentLine.delay - (prevLine?.delay || 0)
      : 300;

    const timeout = setTimeout(() => {
      setVisibleLines((v) => v + 1);
    }, delay);
    return () => clearTimeout(timeout);
  }, [visibleLines, started]);

  // Auto-scroll terminal
  useEffect(() => {
    if (terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  }, [visibleLines, commandText]);

  // Start animation when component enters viewport
  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting && !started) {
          setStarted(true);
        }
      },
      { threshold: 0.3 }
    );

    if (terminalRef.current) {
      observer.observe(terminalRef.current);
    }

    return () => observer.disconnect();
  }, [started]);

  const getLineColor = (type: string) => {
    switch (type) {
      case "command":
        return "text-[#7DD3FC]";
      case "info":
        return "text-[#A1A1AA]";
      case "output":
        return "text-[#E2E8F0]";
      case "label":
        return "text-[#F97316]";
      case "success":
        return "text-[#4ADE80]";
      default:
        return "text-[#A1A1AA]";
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6 }}
      className="w-full max-w-2xl mx-auto"
    >
      <div className="rounded-2xl border border-border overflow-hidden shadow-2xl shadow-black/10">
        {/* Title bar */}
        <div className="flex items-center gap-2 px-4 py-3 bg-[#1E1E1E] border-b border-white/10">
          <div className="flex gap-1.5">
            <div className="w-3 h-3 rounded-full bg-[#FF5F57]" />
            <div className="w-3 h-3 rounded-full bg-[#FEBC2E]" />
            <div className="w-3 h-3 rounded-full bg-[#28C840]" />
          </div>
          <span className="text-xs text-white/30 font-mono ml-2">
            brave-trace — terminal
          </span>
        </div>

        {/* Terminal body */}
        <div
          ref={terminalRef}
          className="bg-[#1A1A1A] p-5 h-[380px] overflow-y-auto font-mono text-sm leading-7"
        >
          {/* Command line with typing */}
          <div className="flex">
            <span className="text-[#7DD3FC]">{commandText}</span>
            {isTyping && (
              <span className="inline-block w-2 h-5 bg-[#7DD3FC] ml-0.5 animate-pulse" />
            )}
          </div>

          {/* Output lines */}
          {terminalLines.slice(1, visibleLines).map((line, i) => (
            <div key={i} className={`${getLineColor(line.type)} min-h-[1.75rem]`}>
              {line.text}
            </div>
          ))}

          {/* Blinking cursor at end */}
          {visibleLines >= terminalLines.length && (
            <div className="flex mt-1">
              <span className="text-[#7DD3FC]">$ </span>
              <span className="inline-block w-2 h-5 bg-[#7DD3FC] ml-0.5 animate-pulse" />
            </div>
          )}
        </div>
      </div>
    </motion.div>
  );
}
