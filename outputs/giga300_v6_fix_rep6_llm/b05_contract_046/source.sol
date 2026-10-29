pragma solidity ^0.4.18;

contract TokenSale {
    address public creator;
    ERC20Token public tokenContract;
    uint256 public tokenPrice;
    uint256 public deadline;
    modifier onlyCreator {
        require(msg.sender == creator);
        _;
    }
}

contract ERC20Token is TokenSale {
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function transfer(address _to, uint256 _value) returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function payout() external {
        creator.transfer(this.balance);
    }
    function setPrice(uint256 newPrice) public onlyCreator {
        tokenPrice = newPrice;
    }
    function buyTokens(address beneficiary) payable {
        require(now < deadline && tokenPrice > 0);
        assert(tokenContract.transfer(beneficiary, msg.value * 1 ether / tokenPrice));
    }
    function setDeadline(uint256 newDeadline) public onlyCreator {
        deadline = newDeadline;
    }
}

