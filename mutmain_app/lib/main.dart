import 'package:flutter/material.dart';

void main() {
  runApp(const MutmainApp());
}

class MutmainApp extends StatelessWidget {
  const MutmainApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: "Mutma'inn",
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF1B4F72),
      ),
      home: const RoleSelectionScreen(),
    );
  }
}

// 1. شاشة اختيار الرول (Role Selection)
class RoleSelectionScreen extends StatelessWidget {
  const RoleSelectionScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(30.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(Icons.security, size: 80, color: Color(0xFF1B4F72)),
              const SizedBox(height: 20),
              const Text("Welcome to Mutma'inn", 
                style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold, color: Color(0xFF1B4F72))),
              const Text("Please select your role to continue", style: TextStyle(color: Colors.grey)),
              const SizedBox(height: 40),
              
              _roleButton(context, "Admin (School)", Icons.admin_panel_settings, const AdminDashboard()),
              _roleButton(context, "Parent", Icons.family_restroom, const ParentDashboard()),
              _roleButton(context, "Driver", Icons.directions_bus, const DriverDashboard()),
            ],
          ),
        ),
      ),
    );
  }

  Widget _roleButton(BuildContext context, String title, IconData icon, Widget nextScreen) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 15),
      child: ElevatedButton.icon(
        onPressed: () => Navigator.push(context, MaterialPageRoute(builder: (context) => nextScreen)),
        icon: Icon(icon, color: Colors.white),
        label: Text(title, style: const TextStyle(color: Colors.white, fontSize: 18)),
        style: ElevatedButton.styleFrom(
          backgroundColor: const Color(0xFF1B4F72),
          minimumSize: const Size(double.infinity, 60),
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(15)),
        ),
      ),
    );
  }
}

// 2. واجهة الأدمن (Admin Dashboard)
class AdminDashboard extends StatelessWidget {
  const AdminDashboard({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("School Admin Monitor"), backgroundColor: const Color(0xFF1B4F72), foregroundColor: Colors.white),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          const Card(
            color: Color(0xFFFFEBEE),
            child: ListTile(
              leading: Icon(Icons.warning, color: Colors.red),
              title: Text("Alert: Driver Heart Rate High!", style: TextStyle(fontWeight: FontWeight.bold, color: Colors.red)),
              subtitle: Text("Bus #402 - Driver: Mohammed"),
              trailing: ElevatedButton(onPressed: null, child: Text("Take Action")),
            ),
          ),
          const SizedBox(height: 20),
          const Text("Live Fleet Status", style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
          const ListTile(leading: Icon(Icons.bus_alert), title: Text("Bus 402"), subtitle: Text("Route: Dammam-Khobar")),
          const ListTile(leading: Icon(Icons.bus_alert), title: Text("Bus 105"), subtitle: Text("Route: Dhahran")),
        ],
      ),
    );
  }
}

// 3. واجهة الأهل (Parent Dashboard)
class ParentDashboard extends StatelessWidget {
  const ParentDashboard({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Parent Portal"), backgroundColor: const Color(0xFF1B4F72), foregroundColor: Colors.white),
      body: Padding(
        padding: const EdgeInsets.all(20.0),
        child: Column(
          children: [
            const ListTile(
              leading: CircleAvatar(child: Icon(Icons.person)),
              title: Text("Sara Ahmed"),
              subtitle: Text("Status: In the Bus ✅"),
            ),
            const SizedBox(height: 20),
            Expanded(
              child: Container(
                decoration: BoxDecoration(color: Colors.grey[200], borderRadius: BorderRadius.circular(20)),
                child: const Center(child: Text("Live Map View (Google Maps)")),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// 4. واجهة السائق (Driver Helper View)
class DriverDashboard extends StatelessWidget {
  const DriverDashboard({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Driver Assistant"), backgroundColor: const Color(0xFF1B4F72), foregroundColor: Colors.white),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.camera_front, size: 100, color: Colors.grey),
            const SizedBox(height: 20),
            const Text("rPPG & Emotion Scanning...", style: TextStyle(fontSize: 18)),
            const SizedBox(height: 40),
            ElevatedButton(
              onPressed: () {}, 
              style: ElevatedButton.styleFrom(backgroundColor: Colors.green, minimumSize: const Size(200, 50)),
              child: const Text("Start Trip", style: TextStyle(color: Colors.white)),
            ),
          ],
        ),
      ),
    );
  }
}