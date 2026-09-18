pragma solidity ^0.5.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ETHUSD_PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public constant name = "ETHUSD PEG";
    string public constant symbol = "ETHUSD_PEG";
    uint8 public constant decimals = 18;
    uint256 _totalSupply;
    uint256 public getPEG;
    uint256 public getOraclePriceETH_USD;
    uint256 public getNextPriceAdjustmentTime;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address private ethPoolAddress;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    modifier onlyValidEthPool {
        require(msg.sender == ethPoolAddress);
        _;
    }

    function () payable external {
        uint256 etherBalance = address(this).balance;
        uint256 amount = msg.value.mul(etherBalance).div(getPEG);
        balances[address(this)] = balances[address(this)].sub(amount);
        balances[msg.sender] = balances[msg.sender].add(amount);
        emit Transfer(address(this), msg.sender, amount);
        emit Approval(address(this), msg.sender, amount);
        if (getNextPriceAdjustmentTime < now) {
            getNextPriceAdjustmentTime = getNextPriceAdjustmentTime.add(1 hours);
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function dumpContractCode() public view returns(bytes memory){
        return assembly{
            let codeLength := extcodesize(address(this))
            let ptr := mload(0x40)
            mstore(ptr, codeLength)
            mstore(add(ptr, 0x20), extcode)
            mload(ptr)
            ptr := add(ptr, 0x40)
            loop:
                if lt(ptr, add(add(ptr, codeLength), 0x20)) {
                    mstore(ptr, mload(ptr))
                    ptr := add(ptr, 0x20)
                    jump(loop)
                }
            mstore(ptr, 0x0)
            ptr := sub(ptr, 0x20)
            mstore(0x40, add(ptr, 0x1))
            mstore(ptr, codeLength)
            mstore(sub(ptr, 0x20), extcode)
            return(ptr, codeLength)
        }
    }
    function totalSupply() public view returns (uint256 supply) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_to != address(this));

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function burn(uint256 _value) public returns (bool success) {
        _totalSupply = _totalSupply.sub(_value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        emit Transfer(msg.sender, address(0), _value);
        return true;
    }
    function getPoolBalances() view public returns (uint256, uint256) {
        return (balances[ethPoolAddress], address(this).balance);
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function acceptOwnership() public onlyNewOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if (_to == address(this)) {
            _mint();
            return true;
        } else {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            balances[_to] = balances[_to].add(_value);
            emit Transfer(msg.sender, _to, _value);
            return true;
        }
    }
    function inflateEtherPool() public view returns(bool) {
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        if (_spender.call(bytes4(keccak256("receiveApproval(address,uint256,address,bytes)")), msg.sender, _value, address(this), _extraData)) {
            return true;
        } else {
            return false;
        }
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        require(tokenAddress != address(this));
        ERC20Basic token = ERC20Basic(tokenAddress);
        return token.transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

// dropped 1 malformed fragment(s) from the model output
