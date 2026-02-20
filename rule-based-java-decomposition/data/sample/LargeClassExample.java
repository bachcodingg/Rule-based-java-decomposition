package com.example.sample;

import java.util.*;
import java.io.*;

/**
 * Sample large class for testing decomposition detection.
 * This class intentionally has too many responsibilities.
 */
public class LargeClassExample {
    
    // Too many fields
    private String name;
    private int id;
    private List<String> items;
    private Map<String, Object> config;
    private boolean active;
    private Date createdAt;
    private Date updatedAt;
    private String description;
    private int counter;
    private double score;
    
    // Constructor
    public LargeClassExample(String name, int id) {
        this.name = name;
        this.id = id;
        this.items = new ArrayList<>();
        this.config = new HashMap<>();
        this.active = true;
        this.createdAt = new Date();
    }
    
    // User management methods
    public void createUser(String username) {
        // Complex logic
        if (username != null && !username.isEmpty()) {
            System.out.println("Creating user: " + username);
        }
    }
    
    public void updateUser(String username, Map<String, String> data) {
        // More complex logic
        for (Map.Entry<String, String> entry : data.entrySet()) {
            System.out.println("Updating: " + entry.getKey());
        }
    }
    
    public void deleteUser(String username) {
        System.out.println("Deleting user: " + username);
    }
    
    // Order management methods
    public void createOrder(int orderId) {
        System.out.println("Creating order: " + orderId);
    }
    
    public void updateOrder(int orderId, String status) {
        System.out.println("Updating order " + orderId + " to " + status);
    }
    
    public void cancelOrder(int orderId) {
        System.out.println("Cancelling order: " + orderId);
    }
    
    // Payment methods
    public void processPayment(double amount) {
        if (amount > 0) {
            System.out.println("Processing payment: $" + amount);
        }
    }
    
    public void refundPayment(double amount) {
        System.out.println("Refunding: $" + amount);
    }
    
    // Notification methods
    public void sendEmail(String to, String subject) {
        System.out.println("Sending email to " + to);
    }
    
    public void sendSMS(String phone, String message) {
        System.out.println("Sending SMS to " + phone);
    }
    
    public void sendPushNotification(String deviceId) {
        System.out.println("Sending push to " + deviceId);
    }
    
    // Report methods
    public void generateReport(String type) {
        switch(type) {
            case "daily":
                generateDailyReport();
                break;
            case "weekly":
                generateWeeklyReport();
                break;
            case "monthly":
                generateMonthlyReport();
                break;
        }
    }
    
    private void generateDailyReport() {
        System.out.println("Generating daily report");
    }
    
    private void generateWeeklyReport() {
        System.out.println("Generating weekly report");
    }
    
    private void generateMonthlyReport() {
        System.out.println("Generating monthly report");
    }
    
    // Utility methods
    public String formatDate(Date date) {
        return date != null ? date.toString() : "";
    }
    
    public boolean validateInput(String input) {
        return input != null && !input.trim().isEmpty();
    }
    
    public int calculateTotal(List<Integer> values) {
        int total = 0;
        for (int v : values) {
            total += v;
        }
        return total;
    }
    
    // Getters and setters
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public int getId() { return id; }
    public void setId(int id) { this.id = id; }
    public List<String> getItems() { return items; }
    public void setItems(List<String> items) { this.items = items; }
    public boolean isActive() { return active; }
    public void setActive(boolean active) { this.active = active; }
}
