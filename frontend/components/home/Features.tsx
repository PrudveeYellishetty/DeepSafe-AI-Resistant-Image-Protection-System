"use client";

import { Card, CardContent } from "@/components/ui/card";
import { Eye, Shield, Droplets, FileCheck, CheckCircle, Brain, Zap, ArrowRight, Upload, Cpu, Download } from "lucide-react";
import { motion, useInView } from "framer-motion";
import { useRef, useState } from "react";

const protectionSteps = [
  {
    step: 1,
    icon: Eye,
    title: "Fawkes Cloaking",
    subtitle: "Neural Network Confusion",
    description: "Advanced adversarial perturbations that cloak facial features, making your face unrecognizable to AI systems while remaining invisible to the human eye.",
    color: "from-blue-500 to-cyan-500",
    solidColor: "#3b82f6",
    glowColor: "rgba(59, 130, 246, 0.5)",
    features: ["Prevents facial recognition", "Imperceptible to humans", "Confuses AI models", "92%+ success rate"],
    techDetails: "Gradient-based adversarial machine learning adds pixel-level perturbations that fool deep neural networks.",
    metrics: { strength: "92%", speed: "~2s", invisibility: "99%" },
  },
  {
    step: 2,
    icon: Shield,
    title: "PhotoGuard Shield",
    subtitle: "Diffusion Model Immunization",
    description: "Protects against AI-powered image manipulation by immunizing your photos against generative models like Stable Diffusion and DALL-E.",
    color: "from-purple-500 to-pink-500",
    solidColor: "#a855f7",
    glowColor: "rgba(168, 85, 247, 0.5)",
    features: ["Blocks AI editing", "Disrupts diffusion models", "Prevents manipulation", "Multi-model defense"],
    techDetails: "Embeds immunization patterns that corrupt the latent space representation used by diffusion-based generative AI.",
    metrics: { strength: "88%", speed: "~3s", coverage: "12+ models" },
  },
  {
    step: 3,
    icon: Droplets,
    title: "Invisible Watermark",
    subtitle: "Robust Ownership Proof",
    description: "Embeds imperceptible digital signatures deep within the image pixels that survive compression, resizing, screenshots, and other transformations.",
    color: "from-cyan-500 to-teal-500",
    solidColor: "#06b6d4",
    glowColor: "rgba(6, 182, 212, 0.5)",
    features: ["Unique signature", "Survives edits", "Encrypted data", "98% recovery rate"],
    techDetails: "Frequency-domain embedding hides watermark data in DCT coefficients, resistant to common image attacks.",
    metrics: { strength: "98%", speed: "~1s", robustness: "High" },
  },
  {
    step: 4,
    icon: FileCheck,
    title: "C2PA Provenance",
    subtitle: "Cryptographic Authenticity",
    description: "Industry-standard Content Authenticity Initiative metadata with tamper-evident cryptographic signatures proving ownership and edit history.",
    color: "from-green-500 to-emerald-500",
    solidColor: "#22c55e",
    glowColor: "rgba(34, 197, 94, 0.5)",
    features: ["Cryptographically signed", "Immutable metadata", "Industry standard", "Chain of custody"],
    techDetails: "Implements C2PA standard with SHA-256 hashing and digital signatures, creating verifiable proof of authenticity.",
    metrics: { strength: "Military", speed: "<1s", standard: "C2PA" },
  },
];

export function Features() {
  const [activeStep, setActiveStep] = useState<number | null>(null);
  const sectionRef = useRef(null);
  const isInView = useInView(sectionRef, { once: true, margin: "-100px" });

  return (
    <section ref={sectionRef} className="py-32 bg-gradient-to-b from-white via-blue-50/30 to-purple-50/30 relative overflow-hidden">
      {/* Animated Background */}
      <div className="absolute inset-0 opacity-20">
        <div className="absolute inset-0" style={{
          backgroundImage: `linear-gradient(to right, #3b82f620 1px, transparent 1px), linear-gradient(to bottom, #3b82f620 1px, transparent 1px)`,
          backgroundSize: '40px 40px',
        }}></div>
      </div>

      {/* Floating Gradient Orbs */}
      <motion.div className="absolute top-20 left-10 w-96 h-96 rounded-full filter blur-3xl opacity-20"
        style={{ background: 'radial-gradient(circle, #3b82f6 0%, transparent 70%)' }}
        animate={{ x: [0, 50, 0], y: [0, -30, 0], scale: [1, 1.2, 1] }}
        transition={{ duration: 20, repeat: Infinity }}
      />
      <motion.div className="absolute bottom-20 right-10 w-96 h-96 rounded-full filter blur-3xl opacity-20"
        style={{ background: 'radial-gradient(circle, #a855f7 0%, transparent 70%)' }}
        animate={{ x: [0, -50, 0], y: [0, 30, 0], scale: [1, 1.3, 1] }}
        transition={{ duration: 25, repeat: Infinity }}
      />

      <div className="container mx-auto px-4 relative z-10 max-w-7xl">
        {/* Header */}
        <motion.div className="text-center max-w-4xl mx-auto mb-20"
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8 }}
        >
          <motion.div className="inline-block mb-4"
            initial={{ scale: 0 }}
            animate={isInView ? { scale: 1 } : {}}
            transition={{ delay: 0.2, type: "spring", stiffness: 200 }}
          >
            <div className="inline-flex items-center space-x-2 bg-gradient-to-r from-blue-100 to-purple-100 px-6 py-2 rounded-full border-2 border-blue-200">
              <Shield className="w-5 h-5 text-blue-600" />
              <span className="text-sm font-semibold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                Protection Pipeline
              </span>
            </div>
          </motion.div>

          <motion.h2 className="text-5xl md:text-6xl font-black mb-6 bg-gradient-to-r from-gray-900 via-blue-900 to-purple-900 bg-clip-text text-transparent"
            initial={{ opacity: 0, y: 20 }}
            animate={isInView ? { opacity: 1, y: 0 } : {}}
            transition={{ delay: 0.3 }}
          >
            4-Layer Defense Roadmap
          </motion.h2>
          <motion.p className="text-xl text-gray-600 leading-relaxed"
            initial={{ opacity: 0 }}
            animate={isInView ? { opacity: 1 } : {}}
            transition={{ delay: 0.4 }}
          >
            Your image travels through four military-grade protection layers, each adding a unique defense mechanism.
          </motion.p>
        </motion.div>

        {/* Process Flow: Upload → Steps → Download */}
        <div className="relative">
          {/* Starting Point - Upload */}
          <motion.div className="flex justify-center mb-12"
            initial={{ opacity: 0, scale: 0 }}
            animate={isInView ? { opacity: 1, scale: 1 } : {}}
            transition={{ delay: 0.5, type: "spring" }}
          >
            <div className="relative">
              <motion.div className="w-24 h-24 rounded-2xl bg-gradient-to-br from-gray-700 to-gray-900 flex items-center justify-center shadow-2xl"
                whileHover={{ scale: 1.1, rotate: 5 }}
              >
                <Upload className="w-12 h-12 text-white" />
              </motion.div>
              <div className="absolute -bottom-8 left-1/2 -translate-x-1/2 whitespace-nowrap">
                <span className="text-sm font-bold text-gray-700">Your Image</span>
              </div>
            </div>
          </motion.div>

          {/* Vertical Timeline/Roadmap */}
          <div className="relative max-w-5xl mx-auto">
            {/* Central Line */}
            <div className="absolute left-1/2 top-0 bottom-0 w-1 -translate-x-1/2 bg-gradient-to-b from-blue-300 via-purple-300 via-cyan-300 to-green-300" />

            {/* Protection Steps */}
            {protectionSteps.map((step, index) => {
              const isLeft = index % 2 === 0;
              const isActive = activeStep === index;
              const IconComponent = step.icon;

              return (
                <motion.div key={step.step} className="relative mb-24 last:mb-12"
                  initial={{ opacity: 0, x: isLeft ? -100 : 100 }}
                  animate={isInView ? { opacity: 1, x: 0 } : {}}
                  transition={{ delay: 0.6 + index * 0.2, duration: 0.6 }}
                  onMouseEnter={() => setActiveStep(index)}
                  onMouseLeave={() => setActiveStep(null)}
                >
                  <div className={`flex items-center ${isLeft ? 'flex-row' : 'flex-row-reverse'} gap-8`}>
                    {/* Content Card */}
                    <motion.div className="w-5/12" whileHover={{ scale: 1.02 }}>
                      <Card className={`overflow-hidden transition-all duration-500 ${isActive ? 'shadow-2xl ring-2 ring-offset-4' : 'shadow-lg hover:shadow-xl'}`}>
                        <div className={`h-2 bg-gradient-to-r ${step.color}`} />
                        <CardContent className="p-6">
                          <motion.div className={`inline-flex items-center justify-center w-12 h-12 rounded-full bg-gradient-to-br ${step.color} text-white font-black text-xl mb-4 shadow-lg`}
                            animate={isActive ? { scale: [1, 1.1, 1] } : { scale: 1 }}
                            transition={{ duration: 1, repeat: isActive ? Infinity : 0 }}
                          >
                            {step.step}
                          </motion.div>

                          <h3 className="text-2xl font-black text-gray-900 mb-1">{step.title}</h3>
                          <p className={`text-sm font-semibold mb-4 bg-gradient-to-r ${step.color} bg-clip-text text-transparent`}>
                            {step.subtitle}
                          </p>
                          <p className="text-gray-700 mb-4 leading-relaxed">{step.description}</p>

                          <div className="space-y-2">
                            {step.features.map((feature, idx) => (
                              <motion.div key={feature} className="flex items-center space-x-2"
                                initial={{ opacity: 0, x: -10 }}
                                animate={isActive ? { opacity: 1, x: 0 } : { opacity: 0.7, x: 0 }}
                                transition={{ delay: idx * 0.1 }}
                              >
                                <CheckCircle className="w-4 h-4 flex-shrink-0" style={{ color: step.solidColor }} />
                                <span className="text-sm text-gray-600">{feature}</span>
                              </motion.div>
                            ))}
                          </div>

                          <div className="mt-4 pt-4 border-t border-gray-200 grid grid-cols-3 gap-2">
                            {Object.entries(step.metrics).map(([key, value]) => (
                              <div key={key} className="text-center">
                                <div className={`text-lg font-black bg-gradient-to-r ${step.color} bg-clip-text text-transparent`}>
                                  {value}
                                </div>
                                <div className="text-xs text-gray-500 capitalize">{key}</div>
                              </div>
                            ))}
                          </div>

                          <motion.div className="mt-4 overflow-hidden"
                            initial={{ height: 0 }}
                            animate={{ height: isActive ? 'auto' : 0 }}
                            transition={{ duration: 0.3 }}
                          >
                            <div className="p-3 rounded-lg bg-gray-900 text-white text-xs font-mono leading-relaxed">
                              <div className="flex items-center space-x-2 mb-2">
                                <Cpu className="w-3 h-3" />
                                <span className="font-bold">Technical Details</span>
                              </div>
                              {step.techDetails}
                            </div>
                          </motion.div>
                        </CardContent>
                      </Card>
                    </motion.div>

                    {/* Center Icon Circle */}
                    <motion.div className="relative z-10 flex-shrink-0"
                      whileHover={{ scale: 1.2, rotate: 360 }}
                      transition={{ duration: 0.6 }}
                    >
                      <motion.div className={`w-20 h-20 rounded-full bg-gradient-to-br ${step.color} flex items-center justify-center shadow-2xl border-4 border-white`}
                        animate={isActive ? { boxShadow: [`0 0 0 0 ${step.glowColor}`, `0 0 0 20px ${step.glowColor}00`] } : {}}
                        transition={{ duration: 1.5, repeat: isActive ? Infinity : 0 }}
                      >
                        <IconComponent className="w-10 h-10 text-white" strokeWidth={2.5} />
                      </motion.div>

                      <motion.div className="absolute top-1/2 -translate-y-1/2"
                        style={{
                          [isLeft ? 'left' : 'right']: '100%',
                          [isLeft ? 'marginLeft' : 'marginRight']: '8px',
                        }}
                        initial={{ opacity: 0 }}
                        animate={isActive ? { opacity: 1 } : { opacity: 0.3 }}
                      >
                        <ArrowRight className={`w-6 h-6 ${isLeft ? '' : 'rotate-180'}`} style={{ color: step.solidColor }} />
                      </motion.div>
                    </motion.div>

                    <div className="w-5/12" />
                  </div>

                  {index < protectionSteps.length - 1 && (
                    <motion.div className="absolute left-1/2 -translate-x-1/2 w-0.5 h-24 top-full"
                      style={{ background: `linear-gradient(to bottom, ${step.solidColor}, ${protectionSteps[index + 1].solidColor})` }}
                      initial={{ scaleY: 0 }}
                      animate={isInView ? { scaleY: 1 } : {}}
                      transition={{ delay: 0.8 + index * 0.2, duration: 0.5 }}
                    />
                  )}
                </motion.div>
              );
            })}
          </div>

          {/* End Point - Download */}
          <motion.div className="flex justify-center mt-12"
            initial={{ opacity: 0, scale: 0 }}
            animate={isInView ? { opacity: 1, scale: 1 } : {}}
            transition={{ delay: 1.8, type: "spring" }}
          >
            <div className="relative">
              <motion.div className="w-24 h-24 rounded-2xl bg-gradient-to-br from-green-500 to-emerald-500 flex items-center justify-center shadow-2xl"
                whileHover={{ scale: 1.1, rotate: -5 }}
                animate={{ boxShadow: ['0 0 0 0 rgba(34, 197, 94, 0.5)', '0 0 0 20px rgba(34, 197, 94, 0)'] }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                <Download className="w-12 h-12 text-white" />
              </motion.div>
              <div className="absolute -bottom-8 left-1/2 -translate-x-1/2 whitespace-nowrap">
                <span className="text-sm font-bold bg-gradient-to-r from-green-600 to-emerald-600 bg-clip-text text-transparent">
                  Protected Image
                </span>
              </div>
            </div>
          </motion.div>
        </div>

        {/* Bottom Stats */}
        <motion.div className="grid grid-cols-2 lg:grid-cols-4 gap-6 mt-24"
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ delay: 2 }}
        >
          {[
            { label: "Protection Layers", value: "4", icon: Shield, color: "from-blue-500 to-cyan-500" },
            { label: "AI Models Blocked", value: "12+", icon: Brain, color: "from-purple-500 to-pink-500" },
            { label: "Success Rate", value: "94%", icon: CheckCircle, color: "from-cyan-500 to-teal-500" },
            { label: "Processing Time", value: "~7s", icon: Zap, color: "from-green-500 to-emerald-500" },
          ].map((stat, idx) => {
            const StatIcon = stat.icon;
            return (
              <motion.div key={stat.label} className="relative group"
                initial={{ opacity: 0, scale: 0.8 }}
                animate={isInView ? { opacity: 1, scale: 1 } : {}}
                transition={{ delay: 2.1 + idx * 0.1 }}
                whileHover={{ y: -5 }}
              >
                <Card className="text-center p-6 hover:shadow-xl transition-all duration-300 border-2 border-transparent group-hover:border-blue-200">
                  <div className={`w-12 h-12 mx-auto mb-3 rounded-xl bg-gradient-to-br ${stat.color} flex items-center justify-center`}>
                    <StatIcon className="w-6 h-6 text-white" />
                  </div>
                  <div className={`text-4xl font-black bg-gradient-to-r ${stat.color} bg-clip-text text-transparent mb-2`}>
                    {stat.value}
                  </div>
                  <div className="text-sm text-gray-600 font-semibold">{stat.label}</div>
                </Card>
              </motion.div>
            );
          })}
        </motion.div>
      </div>
    </section>
  );
}
