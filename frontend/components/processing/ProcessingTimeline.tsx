"use client";

import { Card, CardContent } from "@/components/ui/card";
import { Eye, Shield, Droplets, FileCheck, CheckCircle2, Loader2 } from "lucide-react";
import { motion } from "framer-motion";
import type { ProgressStatus } from "@/lib/api";

interface ProcessingTimelineProps {
  status: ProgressStatus;
}

const stages = [
  { name: "Fawkes Cloaking", icon: Eye, color: "text-blue-500", bgColor: "bg-blue-500/10", range: [5, 30] },
  { name: "PhotoGuard Shield", icon: Shield, color: "text-purple-500", bgColor: "bg-purple-500/10", range: [40, 75] },
  { name: "Invisible Watermark", icon: Droplets, color: "text-cyan-500", bgColor: "bg-cyan-500/10", range: [80, 100] },
  { name: "C2PA Provenance", icon: FileCheck, color: "text-green-500", bgColor: "bg-green-500/10", range: [100, 100] },
];

export function ProcessingTimeline({ status }: ProcessingTimelineProps) {
  const progress = status.progress || 0;
  const appliedProtections = status.applied_protections || [];

  const getStageStatus = (stage: typeof stages[0], index: number) => {
    if (progress >= stage.range[1]) return "complete";
    if (progress >= stage.range[0]) return "active";
    return "pending";
  };

  return (
    <Card>
      <CardContent className="p-6">
        <div className="space-y-6">
          {stages.map((stage, index) => {
            const stageStatus = getStageStatus(stage, index);
            const isEnabled = appliedProtections.some(p => p.toLowerCase().includes(stage.name.toLowerCase().split(' ')[0]));

            return (
              <motion.div
                key={stage.name}
                className="flex items-center space-x-4"
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.1 }}
              >
                {/* Icon */}
                <div className={`w-12 h-12 rounded-lg ${stage.bgColor} flex items-center justify-center flex-shrink-0 relative`}>
                  <stage.icon className={`w-6 h-6 ${stage.color}`} />
                  {stageStatus === "complete" && (
                    <div className="absolute -top-1 -right-1 w-5 h-5 bg-green-500 rounded-full flex items-center justify-center">
                      <CheckCircle2 className="w-3 h-3 text-white" />
                    </div>
                  )}
                  {stageStatus === "active" && (
                    <div className="absolute -top-1 -right-1">
                      <Loader2 className="w-5 h-5 text-primary animate-spin" />
                    </div>
                  )}
                </div>

                {/* Content */}
                <div className="flex-1">
                  <div className="flex items-center justify-between mb-1">
                    <h3 className={`font-semibold ${!isEnabled ? 'text-muted-foreground' : ''}`}>
                      {stage.name}
                    </h3>
                    {!isEnabled && (
                      <span className="text-xs text-muted-foreground">Skipped</span>
                    )}
                    {stageStatus === "complete" && isEnabled && (
                      <span className="text-xs text-green-500 font-medium">✓ Complete</span>
                    )}
                    {stageStatus === "active" && (
                      <span className="text-xs text-primary font-medium">Processing...</span>
                    )}
                  </div>
                  
                  {/* Progress Bar for Active Stage */}
                  {stageStatus === "active" && (
                    <div className="h-1.5 bg-muted rounded-full overflow-hidden">
                      <motion.div
                        className="h-full bg-primary"
                        initial={{ width: 0 }}
                        animate={{ 
                          width: `${((progress - stage.range[0]) / (stage.range[1] - stage.range[0])) * 100}%` 
                        }}
                        transition={{ duration: 0.3 }}
                      />
                    </div>
                  )}
                  
                  {/* Completed Bar */}
                  {stageStatus === "complete" && isEnabled && (
                    <div className="h-1.5 bg-green-500 rounded-full" />
                  )}
                  
                  {/* Pending Bar */}
                  {stageStatus === "pending" && (
                    <div className="h-1.5 bg-muted rounded-full" />
                  )}
                </div>
              </motion.div>
            );
          })}
        </div>
      </CardContent>
    </Card>
  );
}
