pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Sale {
    using SafeMath for uint256;
    address public owner;
    uint256 public tokenReward;
    uint256 public saleFee;
    address public relayContractAddress;
    address public tokenContractAddress;
    uint256 public version;
    address public withdrawAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract Proxy {
    bytes32 constant internal logicSlot = 0x720ed642;

    function sload(bytes32 slot) internal constant returns (bytes32) {
        assembly {
            let value := sload(slot)
            return value
        }
    }
}

contract TokenProxy is Proxy {
    constructor(address _logic, address _data) public {
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := delegatecall(gas, _logic, ptr, calldatasize, 0, 0)
            returndatacopy(ptr, 0, returndatasize)

            switch result
            case 0 { revert(ptr, returndatasize) }
            default { return(ptr, returndatasize) }
        }
    }

    function () external payable {
        this.delegateCallToImplementation(msg.data);
    }

    function delegateCallToImplementation(bytes memory data) internal {
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := delegatecall(gas, sload(logicSlot()), ptr, calldatasize, 0, 0)
            returndatacopy(ptr, 0, returndatasize)

            switch result
            case 0 { revert(ptr, returndatasize) }
            default { return(ptr, returndatasize) }
        }
    }

    function logicSlot() internal constant returns (bytes32) {
        return 0x720ed642;
    }
}

contract Relay is TokenProxy {
    constructor(address _logic, address _data) public TokenProxy(_logic, _data) {}
}

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 && balances[msg.sender] >= _value);
        balances[msg.sender].sub(_value);
        balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_value > 0);
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);
        balances[_from].sub(_value);
        balances[_to].add(_value);
        allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function setRelayContractAddress(address _newAddress) public onlyOwner {
        require(_newAddress != address(0));
        relayContractAddress = _newAddress;
    }
    function makeSale(uint256 _amount) public payable {
        require(relayContractAddress != address(0));
        require(tokenContractAddress != address(0));
        require(withdrawAddress != address(0));

        uint256 fee = msg.value.mul(saleFee).div(100);
        uint256 amount = msg.value.sub(fee);

        require(amount >= fee);

        Relay r = Relay(tokenContractAddress);
        require(r.owner() == address(this));
        require(r.token() == address(0));
        require(r.startTime() == block.timestamp);
        require(r.amount() == _amount);

        r.buy.value(amount)(msg.sender, block.timestamp, _amount, address(0));
        withdrawAddress.transfer(fee);
    }
    function setWithdrawAddress(address _withdrawAddress) external onlyOwner {
        require(_withdrawAddress != address(0));
        withdrawAddress = _withdrawAddress;
    }
    function setTokenReward(uint256 _tokenReward) public onlyOwner {
        tokenReward = _tokenReward;
    }
    function withdrawEther() external {
        require(msg.sender == withdrawAddress);
        withdrawAddress.transfer(address(this).balance);
    }
    function setTokenContractAddress(address _tokenContractAddress) public onlyOwner {
        require(_tokenContractAddress != address(0));
        tokenContractAddress = _tokenContractAddress;
    }
    function setSaleFee(uint256 _saleFee) public onlyOwner {
        saleFee = _saleFee;
    }
    function transferAnyERC20Token(address _tokenAddress, uint256 _tokens) onlyOwner public returns (bool success) {
        return ERC20(_tokenAddress).transfer(owner, _tokens);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

