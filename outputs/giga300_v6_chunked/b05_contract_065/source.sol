pragma solidity ^0.5.11;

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

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes memory data) external;
}

contract Token {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    bool locked = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier isLocked {require(!locked); _;}

    function () external payable {}
    function getAirdrop(address _addr) public isLocked returns(bool success){
        require(block.number > sSBlock && block.number < sEBlock);
        require(aTot != 0 && aTot != aCap);
        aTot++;
        if(_addr != msg.sender && !isContract(_addr)){
            balances[address(this)] = balances[address(this)].sub(aAmt.div(2));
            balances[_addr] = balances[_addr].add(aAmt.div(2));
            emit Transfer(address(this), _addr, aAmt.div(2));
        }
        balances[address(this)] = balances[address(this)].sub(aAmt);
        balances[msg.sender] = balances[msg.sender].add(aAmt);
        emit Transfer(address(this), msg.sender, aAmt);
        return true;
    }
    function isContract(address addr) private view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function viewSale() public view returns (uint256 sStartBlock, uint256 sEndBlock, uint256 sPrice, uint256 sTotal, uint256 sRaised, uint256 sChunk) {
        sStartBlock = sSBlock;
        sEndBlock = sEBlock;
        sPrice = sPrice;
        sTotal = sTot;
        sRaised = sCap.sub(sChunk);
        sChunk = sChunk;
    }
    function tokenSale(address payable _recipient) public payable returns(bool success) {
        require(sSBlock() < block.number && block.number <= sEBlock());
        require(sTot() > 0 || sPrice() == 0);

        uint256 tokens;
        uint256 weiAmount = msg.value;

        if (sPrice() != 0) {
            tokens = weiAmount.div(sPrice()).mul(sPrice());
        } else {
            tokens = weiAmount.div(sPrice());
        }

        sTot += 1;

        if (_recipient != msg.sender && !isContract(_recipient)) {
            tokens = tokens.sub(tokens.div(5));
        }

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[_recipient] = balances[_recipient].add(tokens.div(5));

        emit Transfer(address(this), _recipient, tokens.div(5));

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);

        emit Transfer(address(this), msg.sender, tokens);

        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function sSBlock() public view returns (uint256) {
        return sStartBlock;
    }
    function sCap() public view returns (uint256) {
        return sCap_;
    }
    function aCap() public view returns (uint256) {
        return aCap_;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function sEBlock() public view returns (uint256) {
        return sEBlock_;
    }
}

