import 'package:flutter/material.dart';

class ParentMonitor extends StatelessWidget {
  const ParentMonitor({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      appBar: AppBar(
        title: const Text("Mutma'inn Parent Monitor"),
        backgroundColor: const Color(0xFF1B4F72),
      ),
      body: Padding(
        padding: const EdgeInsets.all(20.0),
        child: Column(
          children: [
            const Card(
              color: Color(0xFFF0F2F5),
              child: ListTile(
                leading: Icon(Icons.location_on, color: Colors.red),
                title: Text("Bus Location: Dammam, Street 10"),
                subtitle: Text("Status: On the way"),
              ),
            ),
            const SizedBox(height: 20),
            Expanded(
              child: Container(
                decoration: BoxDecoration(
                  color: const Color(0xFFF9F9F9),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.blue.withOpacity(0.1)),
                ),
                child: const Center(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(Icons.child_care, size: 80, color: Color(0xFF1B4F72)),
                      S Wood(height: 20),
                      Text("Child Attendance: Checked-in ✅", 
                           style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
                    ],
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}