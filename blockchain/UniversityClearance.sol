// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * @title UniversityClearance
 * @dev Smart contract for managing university clearance records on blockchain
 */
contract UniversityClearance {
    
    // Structures
    struct ClearanceRecord {
        string studentId;
        string department;
        string status; // PENDING, APPROVED, REJECTED
        uint256 timestamp;
        address approvedBy;
        string remarks;
    }
    
    struct Student {
        string studentId;
        string fullName;
        uint256 registrationDate;
        bool exists;
    }
    
    // State variables
    address public owner;
    mapping(string => ClearanceRecord[]) public studentClearances;
    mapping(string => Student) public students;
    mapping(bytes32 => bool) public certificateVerified;
    
    // Events
    event ClearanceApproved(
        string indexed studentId,
        string indexed department,
        address approvedBy,
        uint256 timestamp
    );
    
    event ClearanceRejected(
        string indexed studentId,
        string indexed department,
        string remarks,
        uint256 timestamp
    );
    
    event StudentRegistered(
        string indexed studentId,
        string fullName,
        uint256 timestamp
    );
    
    event CertificateIssued(
        string indexed studentId,
        bytes32 certificateHash,
        uint256 timestamp
    );
    
    // Modifiers
    modifier onlyOwner() {
        require(msg.sender == owner, "Only contract owner can call this function");
        _;
    }
    
    // Constructor
    constructor() {
        owner = msg.sender;
    }
    
    // Functions
    
    /**
     * @dev Register a new student on the blockchain
     */
    function registerStudent(string memory _studentId, string memory _fullName) public onlyOwner {
        require(!students[_studentId].exists, "Student already registered");
        
        students[_studentId] = Student({
            studentId: _studentId,
            fullName: _fullName,
            registrationDate: block.timestamp,
            exists: true
        });
        
        emit StudentRegistered(_studentId, _fullName, block.timestamp);
    }
    
    /**
     * @dev Approve clearance for a student from a department
     */
    function approveClearance(
        string memory _studentId,
        string memory _department,
        string memory _remarks
    ) public {
        require(students[_studentId].exists, "Student not found");
        
        ClearanceRecord memory newRecord = ClearanceRecord({
            studentId: _studentId,
            department: _department,
            status: "APPROVED",
            timestamp: block.timestamp,
            approvedBy: msg.sender,
            remarks: _remarks
        });
        
        studentClearances[_studentId].push(newRecord);
        
        emit ClearanceApproved(_studentId, _department, msg.sender, block.timestamp);
    }
    
    /**
     * @dev Reject clearance for a student from a department
     */
    function rejectClearance(
        string memory _studentId,
        string memory _department,
        string memory _remarks
    ) public {
        require(students[_studentId].exists, "Student not found");
        
        ClearanceRecord memory newRecord = ClearanceRecord({
            studentId: _studentId,
            department: _department,
            status: "REJECTED",
            timestamp: block.timestamp,
            approvedBy: msg.sender,
            remarks: _remarks
        });
        
        studentClearances[_studentId].push(newRecord);
        
        emit ClearanceRejected(_studentId, _department, _remarks, block.timestamp);
    }
    
    /**
     * @dev Get student clearance records
     */
    function getStudentClearances(string memory _studentId) 
        public 
        view 
        returns (ClearanceRecord[] memory) 
    {
        return studentClearances[_studentId];
    }
    
    /**
     * @dev Get student status - count of approvals
     */
    function getStudentStatus(string memory _studentId) 
        public 
        view 
        returns (uint256 approvalCount, uint256 rejectionCount) 
    {
        ClearanceRecord[] memory records = studentClearances[_studentId];
        uint256 approvals = 0;
        uint256 rejections = 0;
        
        for (uint256 i = 0; i < records.length; i++) {
            if (keccak256(abi.encodePacked(records[i].status)) == keccak256(abi.encodePacked("APPROVED"))) {
                approvals++;
            } else if (keccak256(abi.encodePacked(records[i].status)) == keccak256(abi.encodePacked("REJECTED"))) {
                rejections++;
            }
        }
        
        return (approvals, rejections);
    }
    
    /**
     * @dev Issue a clearance certificate
     */
    function issueCertificate(string memory _studentId, bytes32 _certificateHash) public onlyOwner {
        require(students[_studentId].exists, "Student not found");
        require(!certificateVerified[_certificateHash], "Certificate already issued");
        
        certificateVerified[_certificateHash] = true;
        emit CertificateIssued(_studentId, _certificateHash, block.timestamp);
    }
    
    /**
     * @dev Verify a certificate
     */
    function verifyCertificate(bytes32 _certificateHash) public view returns (bool) {
        return certificateVerified[_certificateHash];
    }
    
    /**
     * @dev Get total number of clearance records for a student
     */
    function getClearanceRecordCount(string memory _studentId) public view returns (uint256) {
        return studentClearances[_studentId].length;
    }
    
    /**
     * @dev Get a specific clearance record
     */
    function getClearanceRecord(string memory _studentId, uint256 _index) 
        public 
        view 
        returns (ClearanceRecord memory) 
    {
        require(_index < studentClearances[_studentId].length, "Record index out of bounds");
        return studentClearances[_studentId][_index];
    }
}
