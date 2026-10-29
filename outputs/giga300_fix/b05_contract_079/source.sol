pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

interface OraclizeInterface
{
    function query(uint _timestamp, string _datasource, string _arg1) external payable returns (bytes32 _id);
    function query_withGasLimit(uint _timestamp, string _datasource, string _arg1, uint _gaslimit) external payable returns (bytes32 _id);
    function query2(uint _timestamp, string _datasource, string _arg1, string _arg2) public payable returns (bytes32 _id);
    function query2_withGasLimit(uint _timestamp, string _datasource, string _arg1, string _arg2, uint _gaslimit) public payable returns (bytes32 _id);
    function queryN(uint _timestamp, string _datasource, bytes _argN) public payable returns (bytes32 _id);
    function queryN_withGasLimit(uint _timestamp, string _datasource, bytes _argN, uint _gaslimit) public payable returns (bytes32 _id);
    function getPrice(string _datasource) public returns (uint _dsprice);
    function getPrice(string _datasource, uint gaslimit) public returns (uint _dsprice);

    function useCoupon(address _coupon) public;
    function setProofType(byte _proofType) public;
    function setConfig(bytes32 _config) public;
    function setCustomGasPrice(uint _customGasPrice) public;
    function randomDS_getSessionPubKeyHash() public view returns(bytes32);
}

contract GladiatorsArena {
    address public m_Owner;
    address public partner;
    mapping (address => uint) public gladiatorToPower;
    mapping (address => uint) public gladiatorToCooldown;
    mapping (address => uint) public gladiatorToQueuePosition;
    mapping (address => bool) public trustedContracts;
    uint public m_OwnerFees = 10 finney;
    uint public initGameAt = now + 1 days;
    address public kingGladiator;
    address public kingGladiatorFounder;
    address public oraclizeContract;
    address[] public queue;
    bool private stopped = false;
    event JoinArenaEvent(address indexed _gladiator);
    event FightEvent(address indexed _gladiator1, address indexed _gladiator2, string _result);
    modifier onlyOwner()
    {
        require(msg.sender == m_Owner);
        _;
    }
    modifier onlyTrustedContracts()
    {
        require(trustedContracts[msg.sender]);
        _;
    }
    modifier onlyBeforeInitGame()
    {
        require(now < initGameAt);
        _;
    }
    modifier onlyAfterInitGame()
    {
        require(now >= initGameAt);
        _;
    }
    modifier onlyOraclize()
    {
        require(msg.sender == oraclizeContract);
        _;
    }
    modifier onlyNotStopped()
    {
        require(!stopped);
        _;
    }

    function getGladiatorPower(address _gladiator)
    public
    constant
    returns (uint)
    {
        return gladiatorToPower[_gladiator];
    }
    function removeOrc(address _orc)
    public
    onlyOraclize
    {
        _removeOrc(_orc);
    }
    function _removeOrc(address _orc)
    private
    returns(bool)
    {
        if(queue.length > gladiatorToQueuePosition[_orc] && queue[gladiatorToQueuePosition[_orc]] == _orc &&
           gladiatorToQueuePosition[_orc] < queue.length - 1)
        {
            queue[gladiatorToQueuePosition[_orc]] = queue[queue.length - 1];
            gladiatorToQueuePosition[queue[gladiatorToQueuePosition[_orc]]] = gladiatorToQueuePosition[_orc];
            delete queue[queue.length - 1];
            queue.length--;
            _updateGladiatorCooldown(kingGladiator, gladiatorToCooldown[kingGladiator] + 1);
            return true;
        }else
        {
            return false;
        }
    }
    function _updateGladiatorCooldown(address _gladiator, uint _newCooldown)
    internal
    {
        if(gladiatorToCooldown[_gladiator] <= _newCooldown)
        {
            gladiatorToCooldown[_gladiator] += _incrementTime(gladiatorToCooldown[_gladiator], _newCooldown);
        }
    }
    function _incrementTime(uint _currentTime, uint _newTime)
    internal
    constant
    returns(uint)
    {
        if(_currentTime <= _newTime)
        {
            return (_newTime - _currentTime);
        }else
        {
            return 0;
        }
    }
    function withdraw(uint amount)
    public
    returns(bool)
    {
        if ((msg.sender == m_Owner || msg.sender == partner))
        {
            uint ownerFees = amount.div(10);

            uint fees = ownerFees.add(amount.mul(9).div(10));

            uint finalAmount = fees.sub(ownerFees.mul(9).div(10));

            m_Owner.transfer(finalAmount);
            partner.transfer(ownerFees);
            oraclizeContract.transfer(ownerFees.mul(9).div(10));
            return true;
        }
        else
        {
            if (gladiatorToCooldown[msg.sender] < now && gladiatorToPower[msg.sender] >= amount)
            {
                gladiatorToPower[msg.sender] = SafeMath.sub(gladiatorToPower[msg.sender],amount);
                if (gladiatorToPower[msg.sender] < 0.0001 ether)
                {
                    gladiatorToPower[msg.sender] = 0;
                }
                msg.sender.transfer(amount);
                return true;
            }
            else
            {
                return false;
            }
        }
    }
    function setOraclize(address _oraclize)
    public
    onlyOwner()
    {
        require(stopped);

        oraclizeContract = _oraclize;
        stopped = false;
    }
    function joinArena()
    public
    payable
    returns(bool)
    {
        require(msg.value >= 0.1 ether && msg.sender == tx.origin);

        if(queue.length > gladiatorToQueuePosition[msg.sender] &&
           queue[gladiatorToQueuePosition[msg.sender]] != msg.sender)
        {
            return false;
        }

        if(kingGladiator != address(0))
        {
            if(gladiatorToPower[msg.sender] > gladiatorToPower[kingGladiator])
            {
                kingGladiator = msg.sender;
            }
        }
        else
        {
            kingGladiator = msg.sender;
        }

        return true;
    }
    function setPartner(address _partner)
    public
    onlyOwnerOrTrustedContract
    {
        partner = _partner;
    }
    function fight(address _gladiator, string _result)
    public
    onlyAfterInitGame()
    onlyNotStopped()
    payable
    {
        require(gladiatorToPower[_gladiator] > 0);
        require(_result == "win" || _result == "lose");

        if (_result == "win")
        {

            if (kingGladiator != address(0))
            {
                require(gladiatorToPower[queue[0]] <= gladiatorToPower[kingGladiator]);

                gladiatorToPower[kingGladiator] += gladiatorToPower[_gladiator];
                gladiatorToCooldown[kingGladiator] = initGameAt;

                delete gladiatorToPower[_gladiator];

                if (gladiatorToPower[queue[0]] < gladiatorToPower[kingGladiator])
                {
                    kingGladiator = queue[0];
                    kingGladiatorFounder = msg.sender;
                }

                gladiatorToQueuePosition[_gladiator] = 0;
                gladiatorToQueuePosition[queue[0]] = 0;
                queue[0] = address(0);
                queue.length--;
            }
            else
            {
                kingGladiator = _gladiator;
                kingGladiatorFounder = msg.sender;
            }

            gladiatorToPower[_gladiator] = 0;
            gladiatorToCooldown[_gladiator] = initGameAt;

            JoinArenaEvent(kingGladiator);
        }
        else
        {
            require(queue.length > 0);

            if (gladiatorToPower[queue[0]] <= gladiatorToPower[_gladiator])
            {
                gladiatorToPower[kingGladiator] -= gladiatorToPower[_gladiator];
                gladiatorToCooldown[kingGladiator] = initGameAt;

                gladiatorToPower[_gladiator] = 0;
                gladiatorToCooldown[_gladiator] = initGameAt;

                gladiatorToQueuePosition[kingGladiator] = 0;
                gladiatorToQueuePosition[_gladiator] = 0;

                JoinArenaEvent(kingGladiator);
            }
            else
            {
                gladiatorToPower[_gladiator] = 0;
                gladiatorToCooldown[_gladiator] = initGameAt;

                gladiatorToQueuePosition[_gladiator] = 0;

                JoinArenaEvent(queue[0]);
            }
        }

        FightEvent(_gladiator, queue[0], _result);

        if (msg.value > 0)
        {
            if (_result == "win")
            {
                if (msg.value >= m_OwnerFees)
                {
                    msg.sender.transfer(msg.value - m_OwnerFees);
                    partner.transfer(m_OwnerFees / 2);
                    m_Owner.transfer(m_OwnerFees - (m_OwnerFees / 2));
                }
                else
                {
                    msg.sender.transfer(msg.value);
                }
            }
            else
            {
                msg.sender.transfer(msg.value);
            }
        }
    }
    function getQueueLenght()
    public
    constant
    returns (uint)
    {
        return queue.length;
    }
    function ChangeAddressTrust(address _address, bool _trust)
    public
    onlyOwnerOrTrustedContract
    {
        trustedContracts[_address] = _trust;
    }
    function onlyOwnerOrTrustedContract()
    private
    view
    {
        require((msg.sender == m_Owner) || (trustedContracts[msg.sender]));
    }
    function getGladiatorCooldown(address _gladiator)
    public constant returns (uint)
    {
        return gladiatorToCooldown[_gladiator];
    }
}

