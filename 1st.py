import React, { useState, useEffect, useRef, Suspense } from 'react';
import { motion, AnimatePresence, useScroll, useTransform } from 'framer-motion';
import { 
  User, BookOpen, Target, Clock, Trophy, TrendingUp, Settings, LogOut, 
  Play, CheckCircle, Star, Brain, Zap, Calendar, Award, BarChart3, 
  Moon, Sun, Menu, X, Sparkles, Rocket, GraduationCap, FileText, 
  Video, ExternalLink, Plus, ArrowRight, ChevronDown, Filter, Search,
  Users, Globe, Shield, Lightbulb, Coffee, MessageCircle, Heart,
  Eye, Download, Share2, Bell, Crown, Medal, Flame, ChevronRight
} from 'lucide-react';
import * as THREE from 'three';

const AIPoweredLearningPlatform = () => {
  const [currentPage, setCurrentPage] = useState('landing');
  const [darkMode, setDarkMode] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [user, setUser] = useState({
    name: 'Alex Rivera',
    email: 'alex@example.com',
    level: 'Advanced Learner',
    streak: 42,
    completedPaths: 7,
    totalPoints: 3450,
    rank: 8,
    avatar: '🚀'
  });

  const heroRef = useRef();
  const { scrollYProgress } = useScroll();
  const y = useTransform(scrollYProgress, [0, 1], [0, -50]);

  // Particle animation background
  const ParticleBackground = () => {
    const canvasRef = useRef();

    useEffect(() => {
      const canvas = canvasRef.current;
      const ctx = canvas.getContext('2d');
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;

      const particles = Array.from({ length: 50 }, () => ({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        vx: (Math.random() - 0.5) * 0.5,
        vy: (Math.random() - 0.5) * 0.5,
        size: Math.random() * 3 + 1,
        opacity: Math.random() * 0.5 + 0.2
      }));

      const animate = () => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        particles.forEach(particle => {
          particle.x += particle.vx;
          particle.y += particle.vy;
          
          if (particle.x < 0 || particle.x > canvas.width) particle.vx *= -1;
          if (particle.y < 0 || particle.y > canvas.height) particle.vy *= -1;
          
          ctx.beginPath();
          ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
          ctx.fillStyle = `rgba(59, 130, 246, ${particle.opacity})`;
          ctx.fill();
        });
        
        requestAnimationFrame(animate);
      };
      
      animate();

      const handleResize = () => {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
      };

      window.addEventListener('resize', handleResize);
      return () => window.removeEventListener('resize', handleResize);
    }, []);

    return (
      <canvas
        ref={canvasRef}
        className="fixed inset-0 pointer-events-none opacity-30 dark:opacity-50 z-0"
      />
    );
  };

  // 3D Hero Animation Component
  const HeroAnimation3D = () => {
    const mountRef = useRef();

    useEffect(() => {
      if (!mountRef.current) return;

      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(75, 400 / 400, 0.1, 1000);
      const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
      
      renderer.setSize(400, 400);
      renderer.setClearColor(0x000000, 0);
      
      if (mountRef.current.children.length === 0) {
        mountRef.current.appendChild(renderer.domElement);
      }

      // Create floating brain-like structure
      const brainGroup = new THREE.Group();
      
      // Main brain sphere
      const brainGeometry = new THREE.SphereGeometry(1.5, 32, 32);
      const brainMaterial = new THREE.MeshBasicMaterial({
        color: darkMode ? 0x60a5fa : 0x3b82f6,
        wireframe: true,
        transparent: true,
        opacity: 0.8
      });
      const brain = new THREE.Mesh(brainGeometry, brainMaterial);
      brainGroup.add(brain);

      // Orbiting knowledge nodes
      const nodeGeometry = new THREE.SphereGeometry(0.1, 16, 16);
      const nodes = [];
      for (let i = 0; i < 20; i++) {
        const nodeMaterial = new THREE.MeshBasicMaterial({
          color: new THREE.Color().setHSL((i / 20) * 0.7 + 0.1, 0.8, 0.6)
        });
        const node = new THREE.Mesh(nodeGeometry, nodeMaterial);
        
        const phi = Math.acos(-1 + (2 * i) / 20);
        const theta = Math.sqrt(20 * Math.PI) * phi;
        
        node.position.setFromSphericalCoords(2.5, phi, theta);
        nodes.push({ mesh: node, originalPosition: node.position.clone() });
        brainGroup.add(node);
      }

      scene.add(brainGroup);
      camera.position.z = 5;

      const animate = () => {
        requestAnimationFrame(animate);
        
        brainGroup.rotation.y += 0.005;
        brain.rotation.x += 0.003;
        
        nodes.forEach((node, index) => {
          const time = Date.now() * 0.001;
          const offset = index * 0.5;
          node.mesh.position.copy(node.originalPosition);
          node.mesh.position.multiplyScalar(1 + Math.sin(time + offset) * 0.1);
        });
        
        renderer.render(scene, camera);
      };
      
      animate();

      return () => {
        if (mountRef.current && renderer.domElement && mountRef.current.contains(renderer.domElement)) {
          mountRef.current.removeChild(renderer.domElement);
        }
        renderer.dispose();
      };
    }, [darkMode]);

    return <div ref={mountRef} className="w-full h-full flex items-center justify-center" />;
  };

  // Glassmorphism Card Component
  const GlassCard = ({ children, className = "", ...props }) => (
    <motion.div
      className={`backdrop-blur-xl bg-white/20 dark:bg-gray-900/20 border border-white/30 dark:border-gray-700/30 rounded-2xl shadow-xl ${className}`}
      {...props}
    >
      {children}
    </motion.div>
  );

  // Neumorphic Button Component
  const NeumorphicButton = ({ children, variant = "primary", className = "", onClick, ...props }) => {
    const baseClasses = "px-8 py-4 rounded-2xl font-semibold transition-all duration-300 transform";
    const variants = {
      primary: `bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg hover:shadow-2xl hover:scale-105 ${
        darkMode ? 'shadow-blue-500/25' : 'shadow-blue-500/25'
      }`,
      secondary: `bg-white/10 dark:bg-gray-800/50 backdrop-blur-sm border border-white/20 dark:border-gray-700/30 text-gray-900 dark:text-white hover:bg-white/20 dark:hover:bg-gray-800/70`,
      glass: "bg-white/20 dark:bg-gray-900/20 backdrop-blur-xl border border-white/30 dark:border-gray-700/30 text-gray-900 dark:text-white hover:bg-white/30 dark:hover:bg-gray-900/30"
    };

    return (
      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        className={`${baseClasses} ${variants[variant]} ${className}`}
        onClick={onClick}
        {...props}
      >
        {children}
      </motion.button>
    );
  };

  // Landing Page Component
  const LandingPage = () => {
    const features = [
      {
        icon: Brain,
        title: "AI-Powered Personalization",
        description: "Advanced algorithms create learning paths tailored specifically to your goals, skills, and learning pace.",
        color: "from-blue-500 to-cyan-500"
      },
      {
        icon: Rocket,
        title: "Accelerated Learning",
        description: "Achieve your learning goals 3x faster with our scientifically-backed methodology and adaptive content.",
        color: "from-purple-500 to-pink-500"
      },
      {
        icon: Trophy,
        title: "Gamified Experience",
        description: "Stay motivated with streaks, badges, leaderboards, and achievement systems that make learning addictive.",
        color: "from-yellow-500 to-orange-500"
      },
      {
        icon: Users,
        title: "Global Community",
        description: "Connect with millions of learners worldwide, share progress, and learn together in collaborative spaces.",
        color: "from-green-500 to-emerald-500"
      }
    ];

    const testimonials = [
      {
        name: "Sarah Chen",
        role: "Data Scientist at Google",
        content: "This platform transformed my learning journey. I went from beginner to ML expert in just 6 months!",
        avatar: "👩‍💻",
        rating: 5
      },
      {
        name: "Marcus Rodriguez",
        role: "Full-Stack Developer",
        content: "The AI recommendations are spot-on. It's like having a personal mentor guiding every step of my growth.",
        avatar: "👨‍💻",
        rating: 5
      },
      {
        name: "Emily Johnson",
        role: "Product Manager",
        content: "I love the gamification aspect. Learning feels like playing a game, and I'm addicted to earning badges!",
        avatar: "👩‍🎨",
        rating: 5
      }
    ];

    return (
      <div className="relative min-h-screen overflow-hidden">
        <ParticleBackground />
        
        {/* Navigation */}
        <nav className="relative z-10 p-6">
          <div className="max-w-7xl mx-auto flex items-center justify-between">
            <motion.div 
              initial={{ opacity: 0, x: -50 }}
              animate={{ opacity: 1, x: 0 }}
              className="flex items-center space-x-3"
            >
              <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-xl flex items-center justify-center">
                <Brain className="w-6 h-6 text-white" />
              </div>
              <span className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                LearnAI
              </span>
            </motion.div>

            <motion.div 
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              className="hidden md:flex items-center space-x-8"
            >
              {['Features', 'Pricing', 'About', 'Contact'].map((item) => (
                <a key={item} href="#" className="text-gray-700 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400 transition-colors">
                  {item}
                </a>
              ))}
              <NeumorphicButton 
                variant="secondary" 
                className="px-6 py-2"
                onClick={() => setCurrentPage('auth')}
              >
                Sign In
              </NeumorphicButton>
            </motion.div>

            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setDarkMode(!darkMode)}
              className="p-3 rounded-xl bg-white/10 dark:bg-gray-800/50 backdrop-blur-sm border border-white/20 dark:border-gray-700/30"
            >
              {darkMode ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
            </motion.button>
          </div>
        </nav>

        {/* Hero Section */}
        <section className="relative z-10 pt-20 pb-32 px-6">
          <div className="max-w-7xl mx-auto grid lg:grid-cols-2 gap-12 items-center">
            <motion.div
              initial={{ opacity: 0, y: 50 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8 }}
              className="text-center lg:text-left"
            >
              <motion.div
                initial={{ opacity: 0, scale: 0 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.2 }}
                className="inline-flex items-center px-4 py-2 rounded-full bg-gradient-to-r from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 border border-blue-200 dark:border-blue-800 mb-8"
              >
                <Sparkles className="w-4 h-4 text-blue-600 mr-2" />
                <span className="text-sm font-semibold text-blue-600 dark:text-blue-400">AI-Powered Learning Revolution</span>
              </motion.div>

              <h1 className="text-5xl lg:text-7xl font-bold mb-8 leading-tight">
                <span className="bg-gradient-to-r from-gray-900 to-gray-600 dark:from-white dark:to-gray-300 bg-clip-text text-transparent">
                  Learn Anything
                </span>
                <br />
                <span className="bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 bg-clip-text text-transparent">
                  10x Faster
                </span>
              </h1>

              <p className="text-xl text-gray-600 dark:text-gray-300 mb-12 max-w-2xl">
                Harness the power of artificial intelligence to create personalized learning paths that adapt to your pace, style, and goals. Join millions of learners accelerating their growth.
              </p>

              <div className="flex flex-col sm:flex-row gap-4 justify-center lg:justify-start">
                <NeumorphicButton 
                  variant="primary" 
                  className="text-lg px-10 py-5"
                  onClick={() => {
                    setIsAuthenticated(true);
                    setCurrentPage('dashboard');
                  }}
                >
                  <Rocket className="w-6 h-6 mr-3" />
                  Start Learning Free
                </NeumorphicButton>
                <NeumorphicButton variant="glass" className="text-lg px-10 py-5">
                  <Play className="w-6 h-6 mr-3" />
                  Watch Demo
                </NeumorphicButton>
              </div>

              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 1 }}
                className="mt-12 flex items-center justify-center lg:justify-start space-x-8"
              >
                <div className="text-center">
                  <div className="text-3xl font-bold text-gray-900 dark:text-white">2M+</div>
                  <div className="text-sm text-gray-600 dark:text-gray-400">Active Learners</div>
                </div>
                <div className="text-center">
                  <div className="text-3xl font-bold text-gray-900 dark:text-white">50K+</div>
                  <div className="text-sm text-gray-600 dark:text-gray-400">Learning Paths</div>
                </div>
                <div className="text-center">
                  <div className="text-3xl font-bold text-gray-900 dark:text-white">98%</div>
                  <div className="text-sm text-gray-600 dark:text-gray-400">Success Rate</div>
                </div>
              </motion.div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 1, delay: 0.3 }}
              className="relative"
            >
              <div className="relative w-96 h-96 mx-auto">
                <HeroAnimation3D />
                
                {/* Floating UI Elements */}
                <motion.div
                  animate={{ y: [0, -20, 0] }}
                  transition={{ duration: 3, repeat: Infinity }}
                  className="absolute -top-4 -right-4 z-10"
                >
                  <GlassCard className="p-4">
                    <div className="flex items-center space-x-3">
                      <div className="w-3 h-3 bg-green-400 rounded-full animate-pulse"></div>
                      <span className="text-sm font-medium">AI Learning Active</span>
                    </div>
                  </GlassCard>
                </motion.div>

                <motion.div
                  animate={{ y: [0, 15, 0] }}
                  transition={{ duration: 4, repeat: Infinity, delay: 1 }}
                  className="absolute -bottom-8 -left-8 z-10"
                >
                  <GlassCard className="p-4">
                    <div className="flex items-center space-x-2">
                      <Trophy className="w-5 h-5 text-yellow-500" />
                      <span className="text-sm font-medium">+250 XP Earned</span>
                    </div>
                  </GlassCard>
                </motion.div>
              </div>
            </motion.div>
          </div>
        </section>

        {/* Features Section */}
        <section className="relative z-10 py-32 px-6 bg-gradient-to-r from-blue-50/50 to-purple-50/50 dark:from-gray-900/50 dark:to-gray-800/50">
          <div className="max-w-7xl mx-auto">
            <motion.div
              initial={{ opacity: 0, y: 50 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="text-center mb-20"
            >
              <h2 className="text-4xl lg:text-6xl font-bold mb-6">
                <span className="bg-gradient-to-r from-gray-900 to-gray-600 dark:from-white dark:to-gray-300 bg-clip-text text-transparent">
                  Why Choose Our Platform?
                </span>
              </h2>
              <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
                Experience the future of education with cutting-edge AI technology and innovative learning methodologies.
              </p>
            </motion.div>

            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
              {features.map((feature, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, y: 50 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: index * 0.1 }}
                  whileHover={{ y: -10 }}
                  className="group"
                >
                  <GlassCard className="p-8 h-full hover:shadow-2xl transition-all duration-300">
                    <div className={`w-16 h-16 rounded-2xl bg-gradient-to-r ${feature.color} flex items-center justify-center mb-6 group-hover:scale-110 transition-transform duration-300`}>
                      <feature.icon className="w-8 h-8 text-white" />
                    </div>
                    <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-4">
                      {feature.title}
                    </h3>
                    <p className="text-gray-600 dark:text-gray-300 leading-relaxed">
                      {feature.description}
                    </p>
                  </GlassCard>
                </motion.div>
              ))}
            </div>
          </div>
        </section>

        {/* Testimonials Section */}
        <section className="relative z-10 py-32 px-6">
          <div className="max-w-7xl mx-auto">
            <motion.div
              initial={{ opacity: 0, y: 50 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="text-center mb-20"
            >
              <h2 className="text-4xl lg:text-6xl font-bold mb-6">
                <span className="bg-gradient-to-r from-gray-900 to-gray-600 dark:from-white dark:to-gray-300 bg-clip-text text-transparent">
                  Loved by Learners
                </span>
              </h2>
              <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
                Join thousands of successful learners who've transformed their careers with our platform.
              </p>
            </motion.div>

            <div className="grid md:grid-cols-3 gap-8">
              {testimonials.map((testimonial, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, y: 50 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: index * 0.2 }}
                  whileHover={{ y: -5 }}
                >
                  <GlassCard className="p-8 h-full">
                    <div className="flex items-center mb-4">
                      {[...Array(testimonial.rating)].map((_, i) => (
                        <Star key={i} className="w-5 h-5 text-yellow-400 fill-current" />
                      ))}
                    </div>
                    <p className="text-gray-700 dark:text-gray-300 mb-6 text-lg leading-relaxed">
                      "{testimonial.content}"
                    </p>
                    <div className="flex items-center">
                      <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-2xl mr-4">
                        {testimonial.avatar}
                      </div>
                      <div>
                        <div className="font-semibold text-gray-900 dark:text-white">
                          {testimonial.name}
                        </div>
                        <div className="text-sm text-gray-600 dark:text-gray-400">
                          {testimonial.role}
                        </div>
                      </div>
                    </div>
                  </GlassCard>
                </motion.div>
              ))}
            </div>
          </div>
        </section>

        {/* CTA Section */}
        <section className="relative z-10 py-32 px-6 bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600">
          <div className="max-w-4xl mx-auto text-center">
            <motion.h2
              initial={{ opacity: 0, y: 50 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="text-4xl lg:text-6xl font-bold text-white mb-8"
            >
              Ready to Transform Your Learning?
            </motion.h2>
            <motion.p
              initial={{ opacity: 0, y: 50 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.2 }}
              className="text-xl text-blue-100 mb-12 max-w-2xl mx-auto"
            >
              Join millions of learners who are already accelerating their growth with AI-powered personalization.
            </motion.p>
            <motion.div
              initial={{ opacity: 0, y: 50 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.4 }}
            >
              <NeumorphicButton 
                variant="glass" 
                className="text-xl px-12 py-6 bg-white/20 hover:bg-white/30 border-white/30"
                onClick={() => {
                  setIsAuthenticated(true);
                  setCurrentPage('dashboard');
                }}
              >
                <Rocket className="w-6 h-6 mr-3" />
                Get Started for Free
              </NeumorphicButton>
            </motion.div>
          </div>
        </section>
      </div>
    );
  };

  // Dashboard Page Component
  const Dashboard = () => {
    const stats = [
      { icon: Flame, label: 'Learning Streak', value: user.streak, suffix: ' days', color: 'from-red-500 to-orange-500' },
      { icon: Trophy, label: 'Total Points', value: user.totalPoints, suffix: ' XP', color: 'from-yellow-500 to-amber-500' },
      { icon: Crown, label: 'Global Rank', value: `#${user.rank}`, suffix: '', color: 'from-purple-500 to-pink-500' },
      { icon: BookOpen, label: 'Completed Paths', value: user.completedPaths, suffix: ' paths', color: 'from-green-500 to-emerald-500' }
    ];

    const recentActivities = [
      { type: 'completed', title: 'Completed "React Hooks Mastery"', time: '2 hours ago', points: 150 },
      { type: 'started', title: 'Started "Machine Learning Basics"', time: '1 day ago', points: 0 },
      { type: 'achievement', title: 'Earned "Consistent Learner" badge', time: '2 days ago', points: 100 },
      { type: 'milestone', title: 'Reached 30-day streak milestone', time: '3 days ago', points: 300 }
    ];

    return (
      <div className="space-y-8">
        <ParticleBackground />
        
        {/* Welcome Hero */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="relative overflow-hidden rounded-3xl"
        >
          <div className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 p-8 lg:p-12">
            <div className="relative z-10 grid lg:grid-cols-2 gap-8 items-center">
              <div>
                <motion.h1
                  initial={{ opacity: 0, x: -50 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.2 }}
                  className="text-3xl lg:text-5xl font-bold text-white mb-4"
                >
                  Welcome back, {user.name}! 🎉
                </motion.h1>
                <motion.p
                  initial={{ opacity: 0, x: -50 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.3 }}
                  className="text-lg text-blue-100 mb-8"
                >
                  You're on fire! Keep up your {user.streak}-day learning streak and continue growing your skills.
                </motion.p>
                <motion.div
                  initial={{ opacity: 0, x: -50 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.4 }}
                  className="flex flex-wrap gap-4"
                >
                  <NeumorphicButton variant="glass" className="bg-white/20 hover:bg-white/30 border-white/30">
                    <Plus className="w-5 h-5 mr-2" />
                    New Learning Path
                  </NeumorphicButton>
                  <NeumorphicButton variant="glass" className="bg-white/20 hover:bg-white/30 border-white/30">
                    <Play className="w-5 h-5 mr-2" />
                    Continue Learning
                  </NeumorphicButton>
                </motion.div>
              </div>
              
              <div className="relative h-80">
                <HeroAnimation3D />
              </div>
            </div>
          </div>
        </motion.div>

        {/* Stats Grid */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
          {stats.map((stat, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 50 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              whileHover={{ y: -5 }}
            >
              <GlassCard className="p-6 group cursor-pointer hover:shadow-2xl transition-all duration-300">
                <div className="flex items-center justify-between mb-4">
                  <div className={`w-12 h-12 rounded-2xl bg-gradient-to-r ${stat.color} flex items-center justify-center group-hover:scale-110 transition-transform duration-300`}>
                    <stat.icon className="w-6 h-6 text-white" />
                  </div>
                  <div className="text-right">
                    <div className="text-2xl lg:text-3xl font-bold text-gray-900 dark:text-white">
                      {stat.value}
                      <span className="text-sm text-gray-500 dark:text-gray-400">{stat.suffix}</span>
                    </div>
                    <div className="text-sm text-gray-600 dark:text-gray-400">{stat.label}</div>
                  </div>
                </div>
                
                {/* Progress bar for streak */}
                {stat.label === 'Learning Streak' && (
                  <div className="space-y-2">
                    <div className="flex justify-between text-xs text-gray-600 dark:text-gray-400">
                      <span>Goal: 50 days</span>
                      <span>{Math.round((stat.value / 50) * 100)}%</span>
                    </div>
                    <div className="bg-gray-200 dark:bg-gray-700 rounded-full h-2">
                      <motion.div
                        initial={{ width: 0 }}
                        animate={{ width: `${(stat.value / 50) * 100}%` }}
                        transition={{ duration: 1.5, delay: 0.5 }}
                        className="h-full bg-gradient-to-r from-red-500 to-orange-500 rounded-full"
                      />
                    </div>
                  </div>
                )}
              </GlassCard>
            </motion.div>
          ))}
        </div>

        {/* Main Content Grid */}
        <div className="grid lg:grid-cols-3 gap-8">
          {/* Quick Actions */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.6 }}
            className="lg:col-span-2"
          >
            <GlassCard className="p-8">
              <div className="flex items-center justify-between mb-8">
                <h2 className="text-2xl font-bold text-gray-900 dark:text-white flex items-center">
                  <Rocket className="w-7 h-7 mr-3 text-blue-500" />
                  Quick Actions
                </h2>
              </div>

              <div className="grid md:grid-cols-2 gap-6">
                {[
                  {
                    title: "Create Learning Path",
                    description: "Generate a personalized AI-powered learning roadmap",
                    icon: Plus,
                    color: "from-blue-500 to-cyan-500",
                    action: () => setCurrentPage('generator')
                  },
                  {
                    title: "Continue Current Path",
                    description: "Resume your React Development journey",
                    icon: Play,
                    color: "from-green-500 to-emerald-500",
                    action: () => setCurrentPage('paths')
                  },
                  {
                    title: "Explore Resources",
                    description: "Discover curated courses, articles, and tutorials",
                    icon: Search,
                    color: "from-purple-500 to-pink-500",
                    action: () => setCurrentPage('explore')
                  },
                  {
                    title: "Join Study Groups",
                    description: "Connect with learners in your field",
                    icon: Users,
                    color: "from-orange-500 to-red-500",
                    action: () => setCurrentPage('community')
                  }
                ].map((action, index) => (
                  <motion.div
                    key={index}
                    whileHover={{ scale: 1.02, y: -5 }}
                    whileTap={{ scale: 0.98 }}
                    onClick={action.action}
                    className="group cursor-pointer"
                  >
                    <GlassCard className="p-6 h-full hover:shadow-xl transition-all duration-300">
                      <div className={`w-14 h-14 rounded-2xl bg-gradient-to-r ${action.color} flex items-center justify-center mb-4 group-hover:scale-110 transition-transform duration-300`}>
                        <action.icon className="w-7 h-7 text-white" />
                      </div>
                      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                        {action.title}
                      </h3>
                      <p className="text-gray-600 dark:text-gray-400 text-sm leading-relaxed">
                        {action.description}
                      </p>
                      <div className="flex items-center mt-4 text-blue-500 group-hover:text-blue-600 transition-colors">
                        <span className="text-sm font-medium mr-2">Get started</span>
                        <ChevronRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                      </div>
                    </GlassCard>
                  </motion.div>
                ))}
              </div>
            </GlassCard>
          </motion.div>

          {/* Recent Activity */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.8 }}
          >
            <GlassCard className="p-8 h-full">
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-xl font-bold text-gray-900 dark:text-white flex items-center">
                  <Clock className="w-6 h-6 mr-3 text-green-500" />
                  Recent Activity
                </h2>
                <button className="text-blue-500 hover:text-blue-600 text-sm font-medium">
                  View all
                </button>
              </div>

              <div className="space-y-4">
                {recentActivities.map((activity, index) => {
                  const iconMap = {
                    completed: CheckCircle,
                    started: Play,
                    achievement: Award,
                    milestone: Star
                  };
                  const colorMap = {
                    completed: 'text-green-500',
                    started: 'text-blue-500',
                    achievement: 'text-yellow-500',
                    milestone: 'text-purple-500'
                  };
                  
                  const Icon = iconMap[activity.type];
                  
                  return (
                    <motion.div
                      key={index}
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: 1 + index * 0.1 }}
                      className="flex items-start space-x-3 p-3 rounded-xl hover:bg-white/50 dark:hover:bg-gray-800/50 transition-colors"
                    >
                      <div className={`w-8 h-8 rounded-lg bg-gray-100 dark:bg-gray-800 flex items-center justify-center ${colorMap[activity.type]}`}>
                        <Icon className="w-4 h-4" />
                      </div>
                      <div className="flex-1 min-w-0">
                        <p className="text-sm font-medium text-gray-900 dark:text-white truncate">
                          {activity.title}
                        </p>
                        <div className="flex items-center justify-between mt-1">
                          <p className="text-xs text-gray-500">{activity.time}</p>
                          {activity.points > 0 && (
                            <span className="text-xs font-medium text-green-600 bg-green-100 dark:bg-green-900/30 dark:text-green-400 px-2 py-1 rounded-full">
                              +{activity.points} XP
                            </span>
                          )}
                        </div>
                      </div>
                    </motion.div>
                  );
                })}
              </div>
            </GlassCard>
          </motion.div>
        </div>

        {/* Learning Progress Chart */}
        <motion.div
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 1 }}
        >
          <GlassCard className="p-8">
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white flex items-center">
                <BarChart3 className="w-7 h-7 mr-3 text-blue-500" />
                Learning Progress
              </h2>
              <div className="flex space-x-2">
                {['Week', 'Month', 'Year'].map((period) => (
                  <button
                    key={period}
                    className="px-4 py-2 text-sm font-medium text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-blue-400 transition-colors"
                  >
                    {period}
                  </button>
                ))}
              </div>
            </div>

            {/* Mock Progress Chart */}
            <div className="grid grid-cols-7 gap-2 mb-6">
              {Array.from({ length: 7 }, (_, i) => (
                <div key={i} className="text-center">
                  <div className="text-xs text-gray-500 mb-2">
                    {['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][i]}
                  </div>
                  <div className="h-32 bg-gray-100 dark:bg-gray-800 rounded-lg relative overflow-hidden">
                    <motion.div
                      initial={{ height: 0 }}
                      animate={{ height: `${Math.random() * 80 + 20}%` }}
                      transition={{ duration: 1, delay: 1.2 + i * 0.1 }}
                      className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-blue-500 to-purple-500 rounded-lg"
                    />
                  </div>
                  <div className="text-xs text-gray-600 dark:text-gray-400 mt-2">
                    {Math.floor(Math.random() * 4 + 1)}h
                  </div>
                </div>
              ))}
            </div>

            <div className="flex items-center justify-center text-sm text-gray-600 dark:text-gray-400">
              <div className="flex items-center mr-6">
                <div className="w-3 h-3 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full mr-2"></div>
                Weekly average: 2.5 hours
              </div>
              <div className="flex items-center">
                <TrendingUp className="w-4 h-4 mr-1 text-green-500" />
                +15% from last week
              </div>
            </div>
          </GlassCard>
        </motion.div>

        {/* Achievement Showcase */}
        <motion.div
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 1.2 }}
        >
          <GlassCard className="p-8">
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white flex items-center">
                <Medal className="w-7 h-7 mr-3 text-yellow-500" />
                Recent Achievements
              </h2>
              <button 
                onClick={() => setCurrentPage('achievements')}
                className="text-blue-500 hover:text-blue-600 text-sm font-medium flex items-center"
              >
                View all
                <ChevronRight className="w-4 h-4 ml-1" />
              </button>
            </div>

            <div className="grid md:grid-cols-4 gap-6">
              {[
                { name: 'Streak Master', description: '30-day learning streak', icon: '🔥', earned: true, rarity: 'rare' },
                { name: 'Knowledge Seeker', description: 'Read 50 articles', icon: '📚', earned: true, rarity: 'common' },
                { name: 'Project Champion', description: 'Complete 5 projects', icon: '🏆', earned: false, rarity: 'epic' },
                { name: 'Speed Learner', description: 'Finish path in record time', icon: '⚡', earned: false, rarity: 'legendary' }
              ].map((badge, index) => {
                const rarityColors = {
                  common: 'from-gray-400 to-gray-600',
                  rare: 'from-blue-400 to-blue-600',
                  epic: 'from-purple-400 to-purple-600',
                  legendary: 'from-yellow-400 to-orange-500'
                };
                
                return (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, scale: 0 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 1.4 + index * 0.1 }}
                    whileHover={{ scale: 1.05, y: -5 }}
                    className={`relative p-4 rounded-2xl border-2 transition-all duration-300 ${
                      badge.earned 
                        ? 'border-transparent bg-gradient-to-br from-green-50 to-emerald-50 dark:from-green-900/20 dark:to-emerald-900/20' 
                        : 'border-gray-200 dark:border-gray-700 bg-gray-50/50 dark:bg-gray-800/50 opacity-60'
                    }`}
                  >
                    <div className="text-center">
                      <div className={`w-16 h-16 rounded-2xl bg-gradient-to-r ${rarityColors[badge.rarity]} flex items-center justify-center text-2xl mb-3 mx-auto ${
                        badge.earned ? 'shadow-lg' : 'grayscale'
                      }`}>
                        {badge.icon}
                      </div>
                      <h3 className={`font-semibold mb-1 ${
                        badge.earned ? 'text-gray-900 dark:text-white' : 'text-gray-500 dark:text-gray-400'
                      }`}>
                        {badge.name}
                      </h3>
                      <p className={`text-xs leading-relaxed ${
                        badge.earned ? 'text-gray-600 dark:text-gray-300' : 'text-gray-400 dark:text-gray-500'
                      }`}>
                        {badge.description}
                      </p>
                      
                      {badge.earned && (
                        <motion.div
                          initial={{ scale: 0 }}
                          animate={{ scale: 1 }}
                          transition={{ delay: 1.6 + index * 0.1 }}
                          className="absolute -top-2 -right-2 w-6 h-6 bg-green-500 rounded-full flex items-center justify-center"
                        >
                          <CheckCircle className="w-4 h-4 text-white" />
                        </motion.div>
                      )}
                      
                      <div className={`text-xs font-medium mt-2 px-2 py-1 rounded-full ${
                        badge.rarity === 'legendary' ? 'bg-gradient-to-r from-yellow-100 to-orange-100 text-orange-700' :
                        badge.rarity === 'epic' ? 'bg-gradient-to-r from-purple-100 to-pink-100 text-purple-700' :
                        badge.rarity === 'rare' ? 'bg-gradient-to-r from-blue-100 to-cyan-100 text-blue-700' :
                        'bg-gradient-to-r from-gray-100 to-gray-200 text-gray-700'
                      }`}>
                        {badge.rarity.charAt(0).toUpperCase() + badge.rarity.slice(1)}
                      </div>
                    </div>
                  </motion.div>
                );
              })}
            </div>
          </GlassCard>
        </motion.div>
      </div>
    );
  };

  // Sidebar Component
  const Sidebar = () => {
    const menuItems = [
      { id: 'dashboard', label: 'Dashboard', icon: BarChart3, color: 'text-blue-500' },
      { id: 'generator', label: 'Create Path', icon: Plus, color: 'text-green-500' },
      { id: 'paths', label: 'My Paths', icon: BookOpen, color: 'text-purple-500' },
      { id: 'explore', label: 'Explore', icon: Search, color: 'text-orange-500' },
      { id: 'community', label: 'Community', icon: Users, color: 'text-pink-500' },
      { id: 'achievements', label: 'Achievements', icon: Trophy, color: 'text-yellow-500' },
      { id: 'profile', label: 'Profile', icon: User, color: 'text-indigo-500' },
      { id: 'settings', label: 'Settings', icon: Settings, color: 'text-gray-500' }
    ];

    return (
      <AnimatePresence>
        {(sidebarOpen || !isAuthenticated) && (
          <motion.div
            initial={{ x: -300 }}
            animate={{ x: 0 }}
            exit={{ x: -300 }}
            className="fixed left-0 top-0 h-full w-80 z-50 lg:relative lg:translate-x-0"
          >
            <GlassCard className="h-full rounded-none lg:rounded-2xl lg:m-4 p-0 overflow-hidden">
              {/* Sidebar Header */}
              <div className="p-6 border-b border-white/20 dark:border-gray-700/30">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-purple-600 rounded-2xl flex items-center justify-center">
                      <Brain className="w-7 h-7 text-white" />
                    </div>
                    <div>
                      <h1 className="text-xl font-bold text-gray-900 dark:text-white">LearnAI</h1>
                      <p className="text-xs text-gray-500 dark:text-gray-400">Smart Learning</p>
                    </div>
                  </div>
                  <button
                    onClick={() => setSidebarOpen(false)}
                    className="lg:hidden p-2 rounded-xl bg-gray-100 dark:bg-gray-800"
                  >
                    <X className="w-5 h-5" />
                  </button>
                </div>
              </div>

              {/* Navigation */}
              <nav className="p-4 space-y-2 flex-1">
                {menuItems.map((item) => (
                  <motion.button
                    key={item.id}
                    whileHover={{ x: 8, scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    onClick={() => {
                      setCurrentPage(item.id);
                      setSidebarOpen(false);
                    }}
                    className={`w-full flex items-center px-4 py-3 rounded-2xl text-left transition-all duration-300 group ${
                      currentPage === item.id
                        ? 'bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg shadow-blue-500/25'
                        : 'text-gray-700 dark:text-gray-300 hover:bg-white/50 dark:hover:bg-gray-800/50'
                    }`}
                  >
                    <item.icon className={`w-6 h-6 mr-4 ${
                      currentPage === item.id ? 'text-white' : item.color
                    } group-hover:scale-110 transition-transform duration-200`} />
                    <span className="font-medium">{item.label}</span>
                    {currentPage === item.id && (
                      <motion.div
                        layoutId="activeIndicator"
                        className="ml-auto w-2 h-2 bg-white rounded-full"
                      />
                    )}
                  </motion.button>
                ))}
              </nav>

              {/* User Profile Footer */}
              <div className="p-4 border-t border-white/20 dark:border-gray-700/30">
                <GlassCard className="p-4 bg-gradient-to-r from-blue-50/50 to-purple-50/50 dark:from-blue-900/20 dark:to-purple-900/20">
                  <div className="flex items-center mb-4">
                    <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-purple-600 rounded-2xl flex items-center justify-center text-xl mr-4">
                      {user.avatar}
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="font-semibold text-gray-900 dark:text-white text-sm truncate">
                        {user.name}
                      </p>
                      <p className="text-xs text-gray-500 dark:text-gray-400 truncate">
                        {user.level}
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-center justify-between text-xs text-gray-600 dark:text-gray-400 mb-4">
                    <span>Level Progress</span>
                    <span>85%</span>
                  </div>
                  <div className="bg-gray-200 dark:bg-gray-700 rounded-full h-2 mb-4">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{ width: '85%' }}
                      transition={{ duration: 1.5, delay: 0.5 }}
                      className="h-full bg-gradient-to-r from-blue-500 to-purple-600 rounded-full"
                    />
                  </div>
                  
                  <motion.button
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    onClick={() => {
                      setIsAuthenticated(false);
                      setCurrentPage('landing');
                    }}
                    className="w-full flex items-center justify-center px-4 py-2 text-sm text-gray-600 dark:text-gray-400 hover:text-gray-800 dark:hover:text-gray-200 transition-colors duration-200"
                  >
                    <LogOut className="w-4 h-4 mr-2" />
                    Sign Out
                  </motion.button>
                </GlassCard>
              </div>
            </GlassCard>
          </motion.div>
        )}
      </AnimatePresence>
    );
  };

  // Header Component
  const Header = () => (
    <div className="relative z-40">
      <GlassCard className="m-4 mb-0 lg:mx-8 p-4 rounded-2xl">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="lg:hidden p-3 rounded-xl bg-white/50 dark:bg-gray-800/50 mr-4 hover:bg-white/70 dark:hover:bg-gray-800/70 transition-colors"
            >
              {sidebarOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </motion.button>
            
            <div>
              <h2 className="text-xl font-bold text-gray-900 dark:text-white capitalize">
                {currentPage === 'generator' ? 'AI Path Generator' : 
                 currentPage === 'achievements' ? 'Your Achievements' :
                 currentPage}
              </h2>
              <p className="text-sm text-gray-500 dark:text-gray-400">
                {currentPage === 'dashboard' ? 'Welcome to your learning hub' :
                 currentPage === 'generator' ? 'Create your personalized learning journey' :
                 `Manage your ${currentPage}`}
              </p>
            </div>
          </div>

          <div className="flex items-center space-x-4">
            <motion.button
              whileHover={{ scale: 1.05, rotate: 180 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setDarkMode(!darkMode)}
              className="p-3 rounded-xl bg-white/50 dark:bg-gray-800/50 hover:bg-white/70 dark:hover:bg-gray-800/70 transition-all duration-300"
            >
              {darkMode ? <Sun className="w-5 h-5 text-yellow-500" /> : <Moon className="w-5 h-5 text-blue-500" />}
            </motion.button>
            
            <div className="hidden md:flex items-center bg-gradient-to-r from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-2xl px-4 py-2">
              <Zap className="w-5 h-5 text-yellow-500 mr-2" />
              <span className="text-sm font-bold text-gray-900 dark:text-white">
                {user.totalPoints} XP
              </span>
            </div>

            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="p-3 rounded-xl bg-white/50 dark:bg-gray-800/50 hover:bg-white/70 dark:hover:bg-gray-800/70 transition-colors relative"
            >
              <Bell className="w-5 h-5 text-gray-600 dark:text-gray-400" />
              <div className="absolute -top-1 -right-1 w-3 h-3 bg-red-500 rounded-full flex items-center justify-center">
                <div className="w-1 h-1 bg-white rounded-full animate-pulse"></div>
              </div>
            </motion.button>
          </div>
        </div>
      </GlassCard>
    </div>
  );

  // Main render function
  const renderPage = () => {
    if (!isAuthenticated) {
      return <LandingPage />;
    }
    
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />;
      case 'generator':
        return (
          <div className="text-center py-16">
            <Brain className="w-16 h-16 text-blue-500 mx-auto mb-4" />
            <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">AI Path Generator</h2>
            <p className="text-gray-600 dark:text-gray-400">Coming soon - Create your personalized learning path!</p>
          </div>
        );
      case 'paths':
        return (
          <div className="text-center py-16">
            <BookOpen className="w-16 h-16 text-purple-500 mx-auto mb-4" />
            <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">My Learning Paths</h2>
            <p className="text-gray-600 dark:text-gray-400">Your learning paths will appear here!</p>
          </div>
        );
      default:
        return (
          <div className="text-center py-16">
            <div className="w-16 h-16 bg-gradient-to-r from-gray-200 to-gray-300 rounded-2xl mx-auto mb-4 flex items-center justify-center">
              <span className="text-2xl">🚧</span>
            </div>
            <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">Coming Soon</h2>
            <p className="text-gray-600 dark:text-gray-400">This feature is under development!</p>
          </div>
        );
    }
  };

  return (
    <div className={`min-h-screen transition-all duration-500 ${darkMode ? 'dark bg-gradient-to-br from-gray-900 via-blue-900 to-purple-900' : 'bg-gradient-to-br from-blue-50 via-white to-purple-50'}`}>
      <div className="flex relative">
        {isAuthenticated && <Sidebar />}
        
        <div className="flex-1 flex flex-col min-h-screen relative">
          {isAuthenticated && <Header />}
          
          <main className={`flex-1 ${isAuthenticated ? 'p-4 lg:p-8' : ''}`}>
            <AnimatePresence mode="wait">
              <motion.div
                key={currentPage}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.3 }}
              >
                {renderPage()}
              </motion.div>
            </AnimatePresence>
          </main>
        </div>
      </div>

      {/* Mobile sidebar overlay */}
      <AnimatePresence>
        {sidebarOpen && isAuthenticated && (
          <motion.div
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={() => setSidebarOpen(false)}
            className="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 lg:hidden"
          />
        )}
      </AnimatePresence>
    </div>
  );
};

export default AIPoweredLearningPlatform;