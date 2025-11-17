"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Eye, Shield, Droplets, FileCheck, CheckCircle2, XCircle } from "lucide-react";
import { motion } from "framer-motion";

interface VerificationResult {
  layer: string;
  protected: boolean;
  confidence: number;
  details: string;
  icon: any;
}

interface VerificationResultsProps {
  results: VerificationResult[];
}

const layerIcons: Record<string, any> = {
  "Fawkes Cloaking": Eye,
  "PhotoGuard Shield": Shield,
  "Invisible Watermark": Droplets,
  "C2PA Provenance": FileCheck,
};

const layerColors: Record<string, { bg: string; text: string; border: string }> = {
  "Fawkes Cloaking": { bg: "bg-blue-50", text: "text-blue-700", border: "border-blue-200" },
  "PhotoGuard Shield": { bg: "bg-purple-50", text: "text-purple-700", border: "border-purple-200" },
  "Invisible Watermark": { bg: "bg-cyan-50", text: "text-cyan-700", border: "border-cyan-200" },
  "C2PA Provenance": { bg: "bg-green-50", text: "text-green-700", border: "border-green-200" },
};

export function VerificationResults({ results }: VerificationResultsProps) {
  const protectedCount = results.filter(r => r.protected).length;
  const totalCount = results.length;
  const overallScore = (protectedCount / totalCount) * 100;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="space-y-6"
    >
      {/* Overall Summary */}
      <Card className="border-2 border-primary">
        <CardHeader>
          <CardTitle className="flex items-center justify-between">
            <span>Verification Results</span>
            <div className="flex items-center space-x-2">
              {protectedCount === totalCount ? (
                <>
                  <CheckCircle2 className="w-6 h-6 text-green-500" />
                  <span className="text-green-600 font-semibold">Fully Protected</span>
                </>
              ) : protectedCount > 0 ? (
                <>
                  <CheckCircle2 className="w-6 h-6 text-yellow-500" />
                  <span className="text-yellow-600 font-semibold">Partially Protected</span>
                </>
              ) : (
                <>
                  <XCircle className="w-6 h-6 text-red-500" />
                  <span className="text-red-600 font-semibold">Not Protected</span>
                </>
              )}
            </div>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            <div className="flex justify-between text-sm">
              <span className="font-medium">Overall Protection Score</span>
              <span className="text-muted-foreground">{protectedCount} of {totalCount} layers active</span>
            </div>
            <Progress value={overallScore} className="h-3" />
            <p className="text-sm text-muted-foreground">
              {overallScore === 100 
                ? "This image has all protection layers applied and verified."
                : overallScore > 0
                ? "This image has some protection layers applied. Review each layer below."
                : "This image does not appear to have any protection layers."}
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Individual Layer Results */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {results.map((result, index) => {
          const Icon = layerIcons[result.layer] || Shield;
          const colors = layerColors[result.layer] || { bg: "bg-gray-50", text: "text-gray-700", border: "border-gray-200" };
          
          return (
            <motion.div
              key={result.layer}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card className={`${result.protected ? 'border-green-200' : 'border-red-200'} border-2`}>
                <CardHeader>
                  <div className="flex items-start justify-between">
                    <div className="flex items-center space-x-3">
                      <div className={`w-12 h-12 rounded-lg ${colors.bg} flex items-center justify-center`}>
                        <Icon className={`w-6 h-6 ${colors.text}`} />
                      </div>
                      <div>
                        <h3 className="font-semibold">{result.layer}</h3>
                        <div className="flex items-center space-x-2 mt-1">
                          {result.protected ? (
                            <CheckCircle2 className="w-4 h-4 text-green-500" />
                          ) : (
                            <XCircle className="w-4 h-4 text-red-500" />
                          )}
                          <span className={`text-sm font-medium ${result.protected ? 'text-green-600' : 'text-red-600'}`}>
                            {result.protected ? 'Protected' : 'Not Protected'}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                </CardHeader>
                <CardContent className="space-y-3">
                  {/* Confidence Score */}
                  <div>
                    <div className="flex justify-between text-sm mb-1">
                      <span className="text-muted-foreground">Confidence</span>
                      <span className="font-medium">{result.confidence}%</span>
                    </div>
                    <Progress value={result.confidence} className="h-2" />
                  </div>
                  
                  {/* Details */}
                  <p className="text-sm text-muted-foreground">
                    {result.details}
                  </p>
                </CardContent>
              </Card>
            </motion.div>
          );
        })}
      </div>
    </motion.div>
  );
}
