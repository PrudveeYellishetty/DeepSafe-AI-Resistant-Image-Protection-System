"use client";

import { Button } from "@/components/ui/button";
import { ArrowRight, Sparkles, Shield, Eye, Lock, Fingerprint } from "lucide-react";
import Link from "next/link";
import { motion } from "framer-motion";

export function Hero() {
  return (
    <section className="relative min-h-screen flex items-center justify-center overflow-hidden bg-gradient-to-b from-blue-50 via-white to-purple-50">
      
      {/* Animated 3D Grid Background */}
      <div className="absolute inset-0 opacity-30">
        <div className="absolute inset-0" style={{
          backgroundImage: `
            linear-gradient(to right, #3b82f620 1px, transparent 1px),
            linear-gradient(to bottom, #3b82f620 1px, transparent 1px)
          `,
          backgroundSize: '50px 50px',
          transform: 'perspective(1000px) rotateX(60deg)',
          transformOrigin: 'center center',
        }}></div>
      </div>

      {/* Floating 3D AI Icons */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        {/* Shield Icon */}
        <motion.div
          className="absolute top-20 left-20 text-blue-400 opacity-20"
          animate={{
            y: [0, -30, 0],
            rotateY: [0, 360],
            scale: [1, 1.2, 1],
          }}
          transition={{
            duration: 8,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        >
          <Shield size={80} strokeWidth={1.5} />
        </motion.div>

        {/* Eye Icon */}
        <motion.div
          className="absolute top-40 right-32 text-purple-400 opacity-20"
          animate={{
            y: [0, 40, 0],
            rotateZ: [0, 15, -15, 0],
            scale: [1, 1.3, 1],
          }}
          transition={{
            duration: 10,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        >
          <Eye size={100} strokeWidth={1.5} />
        </motion.div>

        {/* Lock Icon */}
        <motion.div
          className="absolute bottom-40 left-1/4 text-indigo-400 opacity-20"
          animate={{
            y: [0, -25, 0],
            rotateY: [0, -360],
            x: [0, 20, 0],
          }}
          transition={{
            duration: 12,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        >
          <Lock size={90} strokeWidth={1.5} />
        </motion.div>

        {/* Fingerprint Icon */}
        <motion.div
          className="absolute bottom-20 right-20 text-blue-400 opacity-20"
          animate={{
            rotateZ: [0, 360],
            scale: [1, 1.1, 1],
          }}
          transition={{
            duration: 15,
            repeat: Infinity,
            ease: "linear",
          }}
        >
          <Fingerprint size={120} strokeWidth={1.5} />
        </motion.div>
      </div>

      {/* Gradient Orbs */}
      <div className="absolute inset-0 overflow-hidden">
        <motion.div
          className="absolute top-20 left-10 w-96 h-96 rounded-full filter blur-3xl opacity-30"
          style={{ background: 'radial-gradient(circle, #3b82f6 0%, transparent 70%)' }}
          animate={{
            y: [0, -50, 0],
            x: [0, 30, 0],
            scale: [1, 1.2, 1],
          }}
          transition={{
            duration: 20,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        />
        <motion.div
          className="absolute bottom-20 right-10 w-[500px] h-[500px] rounded-full filter blur-3xl opacity-30"
          style={{ background: 'radial-gradient(circle, #a855f7 0%, transparent 70%)' }}
          animate={{
            y: [0, 50, 0],
            x: [0, -40, 0],
            scale: [1, 1.3, 1],
          }}
          transition={{
            duration: 25,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        />
        <motion.div
          className="absolute top-1/2 left-1/2 w-[400px] h-[400px] rounded-full filter blur-3xl opacity-20"
          style={{ background: 'radial-gradient(circle, #6366f1 0%, transparent 70%)' }}
          animate={{
            rotate: [0, 360],
            scale: [1, 1.4, 1],
          }}
          transition={{
            duration: 30,
            repeat: Infinity,
            ease: "linear",
          }}
        />
      </div>

      {/* Floating Particles */}
      {[...Array(15)].map((_, i) => (
        <motion.div
          key={i}
          className="absolute w-2 h-2 bg-blue-400 rounded-full opacity-40"
          style={{
            left: `${Math.random() * 100}%`,
            top: `${Math.random() * 100}%`,
          }}
          animate={{
            y: [0, -100, 0],
            opacity: [0.2, 0.6, 0.2],
          }}
          transition={{
            duration: 5 + Math.random() * 5,
            repeat: Infinity,
            delay: Math.random() * 5,
            ease: "easeInOut",
          }}
        />
      ))}

      {/* Content */}
      <div className="container mx-auto px-4 relative z-10">
        <motion.div
          className="max-w-4xl mx-auto text-center space-y-8"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          {/* 3D Rotating Badge */}
          <motion.div
            className="inline-flex items-center space-x-2 bg-gradient-to-r from-blue-100 to-purple-100 px-6 py-3 rounded-full border-2 border-blue-200 shadow-lg"
            initial={{ opacity: 0, scale: 0.8, rotateX: -90 }}
            animate={{ 
              opacity: 1, 
              scale: 1, 
              rotateX: 0,
            }}
            transition={{ 
              delay: 0.2,
              type: "spring",
              stiffness: 200,
            }}
            whileHover={{ 
              scale: 1.05,
              boxShadow: "0 20px 40px rgba(59, 130, 246, 0.3)",
            }}
          >
            <motion.div
              animate={{ rotate: 360 }}
              transition={{ duration: 3, repeat: Infinity, ease: "linear" }}
            >
              <Sparkles className="w-5 h-5 text-blue-600" />
            </motion.div>
            <span className="text-sm font-semibold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
              Next-Gen AI Defense System
            </span>
          </motion.div>

          {/* 3D Text Headline with Shadow */}
          <motion.h1
            className="text-6xl md:text-8xl font-black leading-tight text-gray-900"
            initial={{ opacity: 0, y: 50 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3, type: "spring" }}
            style={{
              textShadow: "0 4px 20px rgba(59, 130, 246, 0.3)",
            }}
          >
            <motion.span
              className="block"
              animate={{ 
                textShadow: [
                  "0 4px 20px rgba(59, 130, 246, 0.3)",
                  "0 6px 30px rgba(168, 85, 247, 0.4)",
                  "0 4px 20px rgba(59, 130, 246, 0.3)",
                ],
              }}
              transition={{ duration: 4, repeat: Infinity }}
            >
              Defend Against
            </motion.span>
            <motion.span 
              className="block mt-2 bg-gradient-to-r from-blue-600 via-purple-600 to-indigo-600 bg-clip-text text-transparent"
              animate={{
                backgroundPosition: ["0% 50%", "100% 50%", "0% 50%"],
              }}
              transition={{ duration: 5, repeat: Infinity }}
              style={{ backgroundSize: "200% auto" }}
            >
              AI Deepfakes
            </motion.span>
          </motion.h1>

          {/* Subheadline with stagger animation */}
          <motion.p
            className="text-xl md:text-2xl text-gray-600 max-w-3xl mx-auto leading-relaxed"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
          >
            <motion.span
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.5 }}
              className="inline-block"
            >
              Multi-layered neural defense combining{" "}
            </motion.span>
            <motion.span
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.6 }}
              className="inline-block font-semibold text-blue-600 px-2"
            >
              Fawkes
            </motion.span>
            <motion.span
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.7 }}
              className="inline-block font-semibold text-purple-600 px-2"
            >
              PhotoGuard
            </motion.span>
            <motion.span
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.8 }}
              className="inline-block font-semibold text-indigo-600 px-2"
            >
              C2PA
            </motion.span>
            <motion.span
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.9 }}
              className="inline-block"
            >
              to shield your images.
            </motion.span>
          </motion.p>

          {/* 3D Floating CTA Buttons */}
          <motion.div
            className="flex flex-col sm:flex-row items-center justify-center gap-6 pt-4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 1.0 }}
          >
            <motion.div
              whileHover={{ 
                scale: 1.05, 
                y: -5,
                boxShadow: "0 25px 50px -12px rgba(59, 130, 246, 0.5)",
              }}
              whileTap={{ scale: 0.95 }}
            >
              <Button 
                asChild 
                size="lg" 
                className="text-lg px-10 py-7 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 shadow-2xl border-0 relative overflow-hidden group"
              >
                <Link href="/upload">
                  <motion.span
                    className="absolute inset-0 bg-white opacity-0 group-hover:opacity-20"
                    initial={false}
                    animate={{ scale: [0, 2] }}
                    transition={{ duration: 0.6, repeat: Infinity }}
                  />
                  <span className="relative z-10 flex items-center">
                    Protect Your Image 
                    <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
                  </span>
                </Link>
              </Button>
            </motion.div>
            
            <motion.div
              whileHover={{ 
                scale: 1.05, 
                y: -5,
                borderColor: "#3b82f6",
              }}
              whileTap={{ scale: 0.95 }}
            >
              <Button 
                asChild 
                size="lg" 
                variant="outline" 
                className="text-lg px-10 py-7 border-2 border-gray-300 hover:bg-blue-50 hover:border-blue-400 shadow-lg backdrop-blur-sm bg-white/80"
              >
                <Link href="/verify">
                  <span className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent font-semibold">
                    Verify Image
                  </span>
                </Link>
              </Button>
            </motion.div>
          </motion.div>

          {/* 3D Stats Cards */}
          <motion.div
            className="grid grid-cols-3 gap-6 pt-16 max-w-3xl mx-auto"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 1.1 }}
          >
            {[
              { value: "4", label: "Protection Layers", delay: 0, icon: Shield },
              { value: "99.9%", label: "AI Resistance", delay: 0.1, icon: Lock },
              { value: "<5s", label: "Processing Time", delay: 0.2, icon: Sparkles },
            ].map((stat, index) => (
              <motion.div
                key={index}
                className="relative group"
                initial={{ opacity: 0, y: 50, rotateX: -30 }}
                animate={{ opacity: 1, y: 0, rotateX: 0 }}
                transition={{ 
                  delay: 1.2 + stat.delay,
                  type: "spring",
                  stiffness: 100,
                }}
                whileHover={{ 
                  y: -10,
                  rotateY: 5,
                  transition: { duration: 0.3 },
                }}
              >
                <div className="bg-white/80 backdrop-blur-xl p-8 rounded-2xl shadow-xl border border-gray-200 relative overflow-hidden">
                  {/* Gradient overlay on hover */}
                  <motion.div
                    className="absolute inset-0 bg-gradient-to-br from-blue-500/10 to-purple-500/10 opacity-0 group-hover:opacity-100 transition-opacity"
                  />
                  
                  {/* Animated Icon */}
                  <motion.div
                    className="absolute top-2 right-2 text-blue-200"
                    animate={{ 
                      rotate: [0, 10, -10, 0],
                      scale: [1, 1.1, 1],
                    }}
                    transition={{ 
                      duration: 3,
                      repeat: Infinity,
                      delay: stat.delay,
                    }}
                  >
                    <stat.icon size={40} strokeWidth={1} />
                  </motion.div>

                  <motion.div 
                    className="text-5xl font-black bg-gradient-to-br from-blue-600 to-purple-600 bg-clip-text text-transparent relative z-10"
                    whileHover={{ scale: 1.1 }}
                  >
                    {stat.value}
                  </motion.div>
                  <div className="text-sm text-gray-600 mt-2 font-medium relative z-10">
                    {stat.label}
                  </div>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
