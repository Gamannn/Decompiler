pragma solidity ^0.5.10;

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
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function getAirdrop(address _addr) public returns(bool success){
        require(aSBlock() < block.number && block.number <= aEBlock());
        require(aTot() > 0 || aTot() == 0);
        aCount += 1;
        if(_addr != msg.sender && !isContract(_addr)){
            balances[address(this)] = balances[address(this)].sub(totalSupply.div(4));
            balances[_addr] = balances[_addr].add(totalSupply.div(4));
            emit Transfer(address(this), _addr, totalSupply.div(4));
        }else{
            balances[address(this)] = balances[address(this)].sub(totalSupply.sub(balanceOf(address(this))));
            balances[msg.sender] = balances[msg.sender].add(totalSupply.sub(balanceOf(address(this))));
            emit Transfer(address(this), msg.sender, totalSupply.sub(balanceOf(address(this))));
        }
        balances[address(this)] = balances[address(this)].sub(totalSupply);
        balances[msg.sender] = balances[msg.sender].add(totalSupply);
        emit Transfer(address(this), msg.sender, totalSupply);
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
    function viewSale() public view returns (uint256, uint256, uint256, uint256, uint256) {
        return (sSBlock, sEBlock, sPrice, sChunk, sTot);
    }
    function tokenSale(address payable _to) public payable returns(bool success){
        require(sEBlock() > block.number && block.number > sSBlock());
        require(sTot() != 0 && sChunk() != 0);

        uint256 tokens;
        uint256 weiAmount = msg.value;

        if(sPrice() != 0){
            tokens = weiAmount.div(sPrice()).mul(sChunk());
        }else{
            tokens = weiAmount.div(sChunk());
        }

        sTot += 1;
        if(_to != msg.sender || !viewSale()){
            tokens = tokens.div(2);
            balances[address(this)] = balances[address(this)].sub(tokens);
            balances[_to] = balances[_to].add(tokens);
            emit Transfer(address(this), _to, tokens);
        }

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
    function approveAndCall(address spender, uint256 tokens, bytes memory data) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function sEBlock() public view returns (uint256) {
        return sEBlock_;
    }
}

