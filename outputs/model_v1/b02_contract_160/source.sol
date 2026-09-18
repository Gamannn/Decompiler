pragma solidity ^0.4.24;

contract DepositWithdrawal {
    address public authorizer;
    mapping(address => uint256) public authorizations;
    event AuthorizationGranted(address indexed grantee, uint256 amount);
    event Withdrawal(address indexed recipient, uint256 amount);
    modifier onlyAuthorized(uint256 amount) {
        require(authorizations[msg.sender] >= amount);
        _;
    }

    function authorize(address grantee, uint256 amount) public payable {
        require(msg.sender == authorizer);
        require(this.balance < amount);

        authorizations[grantee] = amount;
    }
    function deposit() external payable {
        require(msg.sender == authorizer);
    }
    function () payable external onlyAuthorized(msg.value) {
        uint256 amount = msg.value + (authorizations[msg.sender] * 1 ether);
        authorizations[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function withdraw(uint256 amount) public {
        require(msg.sender == authorizer);
        assert(authorizer.send(amount));
    }
}
