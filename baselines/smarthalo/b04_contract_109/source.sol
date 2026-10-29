pragma solidity >=0.8.0;

contract OptimizedContract {
string public constant NETWORK_NAME = "Netsolar";

uint256 public constant MAX_VALUE = 3000000000;

uint256 public constant MIN_VALUE = 0;

string public constant SYMBOL = "NSN";

mapping(bytes32 => bytes32) public storageMapA;

address public owner;

uint256 public balance;

address public recipient;

bytes32 public data;

event Transfer(address indexed sender, address indexed receiver, uint256 amount);

function transferValue(address _recipient) public view returns (uint256) {
        address caller = msg.sender;
        return storageMapA[caller];
    }

function setRecipientAndAmount(address _recipient, uint256 _amount) public returns (bool) {
        owner = msg.sender;
        storageMapA[_recipient] = _amount;
        emit Transfer(owner, _recipient, _amount);
        return true;
    }

function updateBalanceAndStorage(address _sender, address _recipient, uint256 _amount) public {
        require(msg.sender == owner);
        require(_amount <= storageMapA[_sender]);

        storageMapA[_sender] -= _amount;
        storageMapA[_recipient] += _amount;
        emit Transfer(_sender, _recipient, _amount);
    }

function getBalance(address _address) public view returns (uint256) {
        return storageMapA[_address];
    }

function transferFunds(uint256 _amount) public {
        require(msg.sender == owner);
        require(_amount <= balance);

        balance -= _amount;
        storageMapA[msg.sender] += _amount;
    }

function setOwner(address _owner) public {
        require(msg.sender == owner);
        owner = _owner;
        storageMapA[_owner] = MAX_VALUE;
    }
}
